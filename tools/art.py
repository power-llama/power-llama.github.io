#!/usr/bin/env python3
"""Draws the font and the small pictures of the theme, from the pixels of the skins.

    tools/art.py

They are in Git: run it again only after a change here, or in the skin Llamelody. It needs Pillow, and the
repository power-llama/skins beside this one (SKINS=/path otherwise).
"""

import importlib.util
import os
import struct
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SKINS = Path(os.environ.get("SKINS", ROOT.parent / "skins"))
STATIC = ROOT / "themes" / "power-llama" / "static"

spec = importlib.util.spec_from_file_location("llamelody", SKINS / "llamelody" / "build.py")
skin = importlib.util.module_from_spec(spec)
spec.loader.exec_module(skin)

# --- The font ---------------------------------------------------------------
#
# The letters of the skins: 5 lines of 4 pixels. A pixel is 100 units, and an em 8 pixels: at 16px, a pixel of
# the font has 2 on the screen. Sizes that are multiples of 8 are sharp.

PIXEL = 100
EM = 8 * PIXEL
ADVANCE = 5 * PIXEL

# Two lines above the letters, from the top: what the skins do not have, for the other languages.
MARKS = {
    "acute": ("..#.", ".#.."), "grave": (".#..", "..#."), "circumflex": (".##.", "#..#"),
    "diaeresis": ("#..#", "...."), "tilde": (".#.#", "#.#."), "ring": (".##.", ".##."),
}
MARKED = {
    "acute": "aáeéiíoóuú", "grave": "aàeèiìoòuù", "circumflex": "aâeêiîoôuû",
    "diaeresis": "aäeëiïoöuü", "tilde": "nñaãoõ", "ring": "aå",
}
SIGNS = {
    "→": ("....", "..#.", "####", "..#.", "...."), "←": ("....", ".#..", "####", ".#..", "...."),
    "▸": (".#..", ".##.", ".###", ".##.", ".#.."), "·": ("....", "....", ".#..", "....", "...."),
    "—": ("....", "....", "####", "....", "...."), "×": ("....", "#.#.", ".#..", "#.#.", "...."),
    ";": (".#..", "....", ".#..", ".#..", "#..."), "’": (".#..", ".#..", "....", "....", "...."),
    "ß": (".##.", "#.#.", "#.##", "#..#", "#.#."), "¿": (".#..", "....", ".##.", "#...", ".##."),
    "¡": (".#..", "....", ".#..", ".#..", ".#.."), "œ": (".###", "#.#.", "#.##", "#.#.", ".###"),
}


def rows_of(char):
    """Lines of the glyph, as (height above the base line, text)."""
    bits = skin.GLYPHS[char]
    text = f"{bits:020b}".replace("0", ".").replace("1", "#")
    return [(4 - i, text[i * 4:i * 4 + 4]) for i in range(5)]


def glyphs():
    found = {" ": []}
    for char in skin.GLYPHS:
        if char not in "åäö":
            found[char] = rows_of(char)
    for char, lines in SIGNS.items():
        found[char] = [(4 - i, line) for i, line in enumerate(lines)]
    for mark, pairs in MARKED.items():
        for base, char in zip(pairs[::2], pairs[1::2]):
            found[char] = rows_of(base) + [(7 - i, line) for i, line in enumerate(MARKS[mark])]
    found["ç"] = rows_of("c") + [(-1, "..#.")]
    for char in list(found):
        if char.upper() != char and len(char.upper()) == 1:
            found[char.upper()] = found[char]
    return found


def outline(rows):
    """A rectangle for each run of pixels."""
    boxes = []
    for y, line in rows:
        x = 0
        while x < 4:
            end = x
            while end < 4 and line[end] == "#":
                end += 1
            if end > x:
                boxes.append((x * PIXEL, y * PIXEL, end * PIXEL, (y + 1) * PIXEL))
            x = end + 1
    if not boxes:
        return b"", None
    box = (min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes))
    points = [p for l, b, r, t in boxes for p in ((l, b), (l, t), (r, t), (r, b))]
    data = struct.pack(">hhhhh", len(boxes), *box)
    data += b"".join(struct.pack(">H", 4 * i + 3) for i in range(len(boxes))) + struct.pack(">H", 0)
    data += b"\x01" * len(points)
    for axis in (0, 1):
        last = 0
        for point in points:
            data += struct.pack(">h", point[axis] - last)
            last = point[axis]
    return data + bytes(-len(data) % 4), box


def font():
    chars = glyphs()
    order = sorted(chars)
    hollow = [(y, "####" if y in (0, 4) else "#..#") for y in range(5)]
    outlines = [outline(hollow)] + [outline(chars[c]) for c in order]
    glyf, loca = b"", [0]
    for data, _ in outlines:
        glyf += data
        loca.append(len(glyf))
    boxes = [box for _, box in outlines if box]
    bounds = (0, min(b[1] for b in boxes), 4 * PIXEL, max(b[3] for b in boxes))
    count = len(outlines)
    top, bottom = 7 * PIXEL, -PIXEL
    points = max(len(data) and struct.unpack(">h", data[:2])[0] for data, _ in outlines)

    # One segment for each character.
    codes = [(ord(c), i + 1) for i, c in enumerate(order)] + [(0xFFFF, 0)]
    n = len(codes)
    power = 1
    while power * 2 <= n:
        power *= 2
    steps = power.bit_length() - 1
    cmap = struct.pack(">HHHH", n * 2, power * 2, steps, (n - power) * 2)
    cmap += b"".join(struct.pack(">H", c) for c, _ in codes) + bytes(2)
    cmap += b"".join(struct.pack(">H", c) for c, _ in codes)
    cmap += b"".join(struct.pack(">H", (g - c) % 65536 if g else 1) for c, g in codes) + bytes(2 * n)
    cmap = struct.pack(">HHHHI", 0, 1, 3, 1, 12) + struct.pack(">HHH", 4, len(cmap) + 6, 0) + cmap

    names = {1: "Llama Pixel", 2: "Regular", 3: "Llama Pixel 1", 4: "Llama Pixel", 5: "Version 1.0", 6: "LlamaPixel"}
    records, texts = b"", b""
    for key, value in names.items():
        value = value.encode("utf-16-be")
        records += struct.pack(">HHHHHH", 3, 1, 0x409, key, len(value), len(texts))
        texts += value
    name = struct.pack(">HHH", 0, len(names), 6 + len(records)) + records + texts

    tables = {
        b"OS/2": struct.pack(
            ">HhHHH10hh10s4I4sHHHhhhHHIIhhHHH", 4, ADVANCE, 400, 5, 0, 400, 400, 0, 100, 400, 400, 0, 300, 50, 250,
            0, bytes(10), 3, 0, 0, 0, b"LLAM", 0x40, min(c for c, _ in codes), 0xFFFF - 1, top, bottom, 0, top,
            -bottom, 1, 0, 5 * PIXEL, 5 * PIXEL, 0, 32, 1),
        b"cmap": cmap,
        b"glyf": glyf,
        b"head": struct.pack(">IIIIHHqqhhhhHHhhh", 0x10000, 0x10000, 0, 0x5F0F3CF5, 3, EM, 0, 0, *bounds, 0, 8, 2, 1, 0),
        b"hhea": struct.pack(">IhhhHhhhhhhhhhhhH", 0x10000, top, bottom, 0, ADVANCE, 0, 0, 4 * PIXEL, 1, 0, 0, 0, 0, 0,
                             0, 0, count),
        b"hmtx": b"".join(struct.pack(">Hh", ADVANCE, box[0] if box else 0) for _, box in outlines),
        b"loca": b"".join(struct.pack(">I", at) for at in loca),
        b"maxp": struct.pack(">IHHHHHHHHHHHHHH", 0x10000, count, points * 4, points, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0),
        b"name": name,
        b"post": struct.pack(">IIhhIIIII", 0x30000, 0, 0, 100, 1, 0, 0, 0, 0),
    }

    def total(data):
        data += bytes(-len(data) % 4)
        return sum(struct.unpack(f">{len(data) // 4}I", data)) & 0xFFFFFFFF

    size = len(tables)
    power = 1 << (size.bit_length() - 1)
    head = struct.pack(">IHHHH", 0x10000, size, power * 16, power.bit_length() - 1, (size - power) * 16)
    at, body, place = 12 + 16 * size, b"", 0
    for tag, data in sorted(tables.items()):
        if tag == b"head":
            place = at + len(body)
        head += tag + struct.pack(">III", total(data), at + len(body), len(data))
        body += data + bytes(-len(data) % 4)
    whole = bytearray(head + body)
    whole[place + 8:place + 12] = struct.pack(">I", (0xB1B0AFBA - total(bytes(whole))) & 0xFFFFFFFF)
    return bytes(whole)


# --- The pictures -----------------------------------------------------------

HOLE = (1, 2, 3)


def picture(name, width, height, draw):
    canvas = skin.Canvas(width, height)
    canvas.fill(0, 0, width, height, HOLE)
    draw(canvas)
    image = Image.new("RGBA", (width, height))
    image.putdata([(*c, 0 if c == HOLE else 255) for row in canvas.rows for c in row])
    image.save(STATIC / "images" / f"{name}.png", optimize=True)


def main():
    (STATIC / "fonts" / "llama-pixel.ttf").write_bytes(font())
    for name, color in (("teal", skin.TEAL), ("gold", skin.rgb(0xF4A62A)), ("pink", skin.PINK), ("cream", skin.CREAM)):
        picture(f"pompom-{name}", 11, 11, lambda c, color=color: skin.pompom(c, 0, 0, 11, 11, 11, color))
    picture("portrait", 26, 29, lambda c: skin.portrait(c, 0, 0))
    picture("weave", 25, 7, lambda c: skin.weave(c, 0, 0, 25))


if __name__ == "__main__":
    main()
