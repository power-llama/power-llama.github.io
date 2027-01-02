#!/usr/bin/env python3
"""Takes the pictures of the site, in every language, without a human.

    tools/shots.py take [NAME...] [--lang en,fr]    all of them, or these ones
    tools/shots.py check                            pages, shots.toml and pictures agree
    tools/shots.py list                             their names, and the pages that show them

shots/shots.toml tells how each picture is taken: settings, steps, positions. The pictures go in
assets/shots/<lang>/. One that shows the same thing as before is not written again.

The program runs in an X server, a home folder and a sound server of its own: neither the screen, the settings,
the player nor the speakers of the user are touched. Linux only.

Needs Xvfb, xdotool, bwrap, ImageMagick, xfwm4, PipeWire, WirePlumber, ffmpeg and Pillow, and beside this repository:
power-llama (POWER_LLAMA=/path), plugins (PLUGINS=/path), i18n (I18N=/path) and skins, up to date. The program is built from there, unless
PROGRAM=/path/to/power-llama gives one.
"""

import argparse
import concurrent.futures
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BESIDE = ROOT.parent
APP = Path(os.environ.get("POWER_LLAMA", BESIDE / "power-llama")).resolve()
PLUGINS = Path(os.environ.get("PLUGINS", BESIDE / "plugins")).resolve()
I18N = Path(os.environ.get("I18N", BESIDE / "i18n")).resolve()
SHOTS = ROOT / "shots" / "shots.toml"
PICTURES = ROOT / "assets" / "shots"
MUSIC = ROOT / ".cache" / "music"

SCALE = 2  # Positions are in points, pictures in pixels.
SCREEN = (1280, 1000)  # Points.
WORKERS = 6
FIRST_DISPLAY = 140
SAME = 40  # Pixels that may differ between two pictures of the same thing.


def load():
    with SHOTS.open("rb") as file:
        return tomllib.load(file)


def languages():
    listed = json.loads((I18N / "languages.json").read_text())["languages"]
    return ["en"] + [language["code"] for language in listed]


# --- What the pages show ----------------------------------------------------


def shown():
    """The names of the pictures, and the pages of the first language that have them."""
    found = {}
    for path in sorted((ROOT / "content" / "en").rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        names = re.findall(r"\]\(([a-z0-9-]+)\)", text)
        names += re.findall(r'^ *shot: ([a-z0-9-]+)$', text, re.M)
        names += re.findall(r'\bname: ([a-z0-9-]+)$', text, re.M)
        for name in names:
            found.setdefault(name, []).append(str(path.relative_to(ROOT / "content" / "en")))
    # The home page changes its picture with the skin.
    for name in ("player", "llamelody"):
        found.setdefault(name, []).append("_index.md")
    return found


def check():
    shots, pages = load()["shot"], shown()
    problems = [f"{', '.join(pages[n])}: no shot named {n}" for n in pages if n not in shots]
    problems += [f"shot {n} is shown nowhere" for n in shots if n not in pages]
    for folder in sorted(PICTURES.iterdir()) if PICTURES.is_dir() else []:
        there = {path.stem for path in folder.glob("*.png")}
        problems += [f"{folder.name}: no picture of {n}" for n in shots if n not in there]
        problems += [f"{folder.name}/{n}.png is in no shot: delete it" for n in sorted(there - set(shots))]
    print("\n".join(problems) or "Everything agrees.")
    return 1 if problems else 0


# --- The files that play ----------------------------------------------------


def compose(tracks):
    """Writes the files of shots.toml, once: made-up titles, and a few notes with a drum."""
    MUSIC.mkdir(parents=True, exist_ok=True)
    for i, track in enumerate(tracks):
        path = MUSIC / f"{track['artist']} - {track['title']}.mp3"
        if path.exists():
            continue
        base = 110 * 2 ** (track.get("key", i) / 12)
        steps = "+".join(
            f"0.12*sin(2*PI*{base * 2 ** (n / 12):.2f}*t*{octave})*exp(-6*mod(t-{k}*0.25,2))*gte(mod(t,2),{k}*0.25)"
            for k, (n, octave) in enumerate([(0, 2), (3, 2), (7, 2), (10, 4), (12, 2), (7, 4), (3, 4), (15, 4)])
        )
        drum = "0.5*sin(2*PI*55*t)*exp(-9*mod(t,0.5))+0.12*(random(0)*2-1)*exp(-30*mod(t+0.25,0.5))"
        hiss = "0.03*(random(1)*2-1)*(0.6+0.4*sin(2*PI*t/2))"
        tune = f"{steps}+{drum}+{hiss}"
        subprocess.run([
            "ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i",
            f"aevalsrc='{tune}|{tune}':s=44100:d=16", "-t", "16", "-c:a", "pcm_s16le", MUSIC / "loop.wav",
        ], check=True)
        tags = [x for key in ("artist", "title", "album", "date", "genre", "track")
                if key in track for x in ("-metadata", f"{key}={track[key]}")]
        subprocess.run([
            "ffmpeg", "-loglevel", "error", "-y", "-stream_loop", "-1", "-i", MUSIC / "loop.wav",
            "-t", str(track["seconds"]), "-b:a", "128k", *tags, "-f", "mp3", path.with_suffix(".part"),
        ], check=True)
        path.with_suffix(".part").rename(path)
    (MUSIC / "loop.wav").unlink(missing_ok=True)
    module = PLUGINS / "code" / "fixtures" / "steps.xm"
    if module.exists():
        shutil.copy(module, MUSIC / "Pan Flute Steps.xm")


# --- Taking a picture -------------------------------------------------------

# What runs inside: a sound server whose only output goes nowhere, a window manager, then the program.
INSIDE = """
mkdir -p -m 700 "$XDG_RUNTIME_DIR"
pipewire & sleep 0.3
wireplumber & pipewire-pulse & sleep 0.7
xfwm4 --compositor=off & sleep 0.5
exec /home/demo/.program "$@"
"""

SINK = """
context.objects = [ { factory = adapter args = {
    factory.name = support.null-audio-sink node.name = speakers node.description = "Speakers"
    media.class = Audio/Sink audio.position = [ FL FR ] object.linger = true } } ]
"""
NO_CARDS = """
wireplumber.profiles = { main = {
    monitor.alsa = disabled monitor.alsa-midi = disabled monitor.bluez = disabled monitor.bluez-midi = disabled
    monitor.v4l2 = disabled monitor.libcamera = disabled } }
"""


def merged(base, changes):
    result = dict(base)
    for key, value in changes.items():
        both = isinstance(value, dict) and isinstance(result.get(key), dict)
        result[key] = merged(result[key], value) if both else value
    return result


def toml(table, name=""):
    """The few types that the settings of the program use."""
    lines, tables = [], []
    for key, value in table.items():
        if isinstance(value, dict):
            tables.append((f"{name}.{key}" if name else key, value))
        else:
            lines.append(f"{key} = {json.dumps(value, ensure_ascii=False)}")
    for path, value in tables:
        lines += ["", f"[{path}]", toml(value, path)]
    return "\n".join(lines)


class Session:
    def __init__(self, shot, settings, lang, display, program):
        self.shot, self.settings, self.lang = shot, settings, lang
        self.display, self.program = f":{display}", program
        self.processes = []
        self.home = Path(tempfile.mkdtemp(prefix="power-llama-shot-"))

    def __enter__(self):
        try:
            self.prepare()
            self.start()
        except BaseException:
            self.__exit__()
            raise
        return self

    def __exit__(self, *_):
        for process in reversed(self.processes):
            process.terminate()
            try:
                process.wait(5)
            except subprocess.TimeoutExpired:
                process.kill()
        shutil.rmtree(self.home, ignore_errors=True)

    def prepare(self):
        config, data = self.home / ".config", self.home / ".local/share/power-llama"
        for folder in ("power-llama", "pipewire/pipewire.conf.d", "wireplumber/wireplumber.conf.d"):
            (config / folder).mkdir(parents=True)
        (config / "pipewire/pipewire.conf.d/sink.conf").write_text(SINK)
        (config / "wireplumber/wireplumber.conf.d/cards.conf").write_text(NO_CARDS)
        settings = merged(merged(self.settings, self.shot.get("settings", {})), {"language": self.lang})
        (config / "power-llama/config.toml").write_text(toml(settings), encoding="utf-8")

        shutil.copytree(I18N / "locales", data / "translations")
        shutil.copy(I18N / "languages.json", data / "translations")
        (data / "plugins").mkdir()
        catalog = PLUGINS / "catalog.json"
        shutil.copy(catalog, data / "plugins")
        for plugin in json.loads(catalog.read_text())["plugins"]:
            if plugin["id"] in self.shot.get("plugins", []):
                package = PLUGINS / "packages" / f"{plugin['id']}-{plugin['version']}.llama"
                shutil.copy(package, data / "plugins" / f"{plugin['id']}.llama")
        (data / "skins").mkdir()
        for path in (BESIDE / "skins").glob("*/*.wsz"):
            shutil.copy(path, data / "skins")
        # Those of the modern view: the official ones, those of the manual, and a picture, which is one too.
        shutil.copytree(ROOT / "shots" / "themes", data / "themes")
        for path in (BESIDE / "skins" / "modern").glob("*/*.poncho"):
            shutil.copy(path, data / "themes")
        shutil.copy(ROOT / "themes/power-llama/static/images/llamelody.jpg", data / "themes")
        if "bookmarks" in self.shot:
            lines = ["#EXTM3U"]
            for name, address in self.shot["bookmarks"]:
                lines += [f"#EXTINF:-1,{name}", address]
            (data / "bookmarks.m3u8").write_text("\n".join(lines) + "\n", encoding="utf-8")

    def start(self):
        width, height = (side * SCALE for side in SCREEN)
        self.log = open(self.home / "log", "w")
        out = {"stdout": self.log, "stderr": self.log}
        self.processes.append(subprocess.Popen(
            ["Xvfb", self.display, "-screen", "0", f"{width}x{height}x24", "-nolisten", "tcp"], **out))
        for _ in range(50):
            if Path(f"/tmp/.X11-unix/X{self.display[1:]}").exists():
                break
            time.sleep(0.1)
        env = {
            "PATH": "/usr/bin:/bin", "HOME": "/home/demo", "DISPLAY": self.display, "LANG": "C.UTF-8",
            "XDG_RUNTIME_DIR": "/tmp/run", "XDG_SESSION_TYPE": "x11", "WINIT_X11_SCALE_FACTOR": str(SCALE),
            "LIBGL_ALWAYS_SOFTWARE": "1", "GALLIUM_DRIVER": self.shot.get("driver", "llvmpipe"),
            "LP_NUM_THREADS": "3",
        }
        files = [f"/home/demo/Music/{name}" for name in self.shot.get("files", self.files)]
        command = [
            "bwrap", "--ro-bind", "/", "/", "--dev", "/dev", "--proc", "/proc", "--tmpfs", "/tmp", "--tmpfs", "/run",
            "--ro-bind-try", "/run/systemd/resolve", "/run/systemd/resolve",
            "--bind", "/tmp/.X11-unix", "/tmp/.X11-unix", "--tmpfs", "/home", "--bind", self.home, "/home/demo",
            "--ro-bind", MUSIC, "/home/demo/Music", "--ro-bind", self.program, "/home/demo/.program",
            "--unshare-pid", "--die-with-parent", "--chdir", "/home/demo",
            "dbus-run-session", "--", "sh", "-c", INSIDE, "sh", *files,
        ]
        self.processes.append(subprocess.Popen(command, env=env, **out))
        modern = merged(self.settings, self.shot.get("settings", {})).get("modern", {})
        size = tuple(int(side) for side in modern["size"]) if modern.get("on") else None
        for _ in range(150):
            # The splash screen is larger than the classic windows.
            if any(w[2:] == size if size else w[2] >= 275 and w[3] in (14, 116) for w in self.windows().values()):
                break
            time.sleep(0.2)
        else:
            raise SystemExit("the player did not start:\n" + (self.home / "log").read_text()[-2000:])
        time.sleep(1.5)

    def run(self, *command, check=True):
        result = subprocess.run([str(part) for part in command], capture_output=True, text=True,
                                env={**os.environ, "DISPLAY": self.display})
        if check and result.returncode:
            raise SystemExit(f"{command}: {result.stderr}")
        return result.stdout

    def windows(self):
        """x, y, width and height, in points, by number: the last one is the newest."""
        found = {}
        for window in self.run("xdotool", "search", "--onlyvisible", "--name", ".", check=False).split():
            text = self.run("xdotool", "getwindowgeometry", "--shell", window, check=False)
            place = dict(line.split("=") for line in text.split() if "=" in line)
            if "WIDTH" in place and int(place["WIDTH"]) < SCREEN[0] * SCALE:
                found[int(window)] = tuple(int(place[key]) // SCALE for key in ("X", "Y", "WIDTH", "HEIGHT"))
        return dict(sorted(found.items()))

    def dialog(self):
        """The newest window that is not one of the player."""
        settings = merged(self.settings, self.shot.get("settings", {}))
        parts = [settings["position"], settings["equalizer"]["position"], settings["playlist"]["position"]]
        if settings["modern"].get("on"):
            parts = [settings["modern"]["position"]]
        parts = [tuple(int(side) for side in part) for part in parts]
        others = [(n, w) for n, w in self.windows().items() if w[:2] not in parts and w[2] > 20 and w[3] > 20]
        if not others:
            raise SystemExit("no window is open")
        return others[-1]

    def step(self, text):
        """`key ctrl+p`, `type jazz`, `click X Y`, `double X Y`, `right X Y`, `move X Y`, `drag X Y X2 Y2`,
        `wheel X Y N`, `in X Y` (click in the window that is open, from its corner), `focus` (gives
        it the keyboard), `wait SECONDS`."""
        verb, _, rest = text.partition(" ")
        point = lambda x, y: ("mousemove", int(float(x) * SCALE), int(float(y) * SCALE))
        if verb == "wait":
            time.sleep(float(rest))
        elif verb == "focus":
            self.run("xdotool", "windowfocus", self.dialog()[0])
        elif verb == "key":
            for keys in rest.split():
                self.run("xdotool", "key", "--clearmodifiers", keys)
                time.sleep(0.15)
        elif verb == "type":
            self.run("xdotool", "type", "--delay", 40, rest)
        elif verb in ("click", "double", "right", "in"):
            x, y = map(float, rest.split())
            if verb == "in":
                _, (left, top, *_) = self.dialog()
                x, y = x + left, y + top
            self.run("xdotool", *point(x, y))
            time.sleep(0.2)
            repeat = 2 if verb == "double" else 1
            self.run("xdotool", "click", "--repeat", repeat, "--delay", 80, 3 if verb == "right" else 1)
            # Window managers do not all give the keyboard to a window without a frame.
            if verb == "click":
                under = self.run("xdotool", "getmouselocation", "--shell").split("WINDOW=")[1].split()[0]
                if int(under) in self.windows():
                    self.run("xdotool", "windowfocus", under, check=False)
        elif verb == "move":
            self.run("xdotool", *point(*rest.split()))
        elif verb == "drag":
            x, y, x2, y2 = rest.split()
            self.run("xdotool", *point(x, y), "mousedown", 1)
            time.sleep(0.1)
            self.run("xdotool", *point((float(x) + float(x2)) / 2, (float(y) + float(y2)) / 2))
            time.sleep(0.1)
            self.run("xdotool", *point(x2, y2))
            time.sleep(0.1)
            self.run("xdotool", "mouseup", 1)
        elif verb == "wheel":
            x, y, n = rest.split()
            self.run("xdotool", *point(x, y), "click", "--repeat", abs(int(n)), "--delay", 60, 5 if int(n) > 0 else 4)
        else:
            raise SystemExit(f"unknown step {text!r}")
        time.sleep(0.3)

    def picture(self):
        from PIL import Image, ImageGrab

        screen = ImageGrab.grab(xdisplay=self.display).convert("RGB")
        crop = self.shot.get("crop", "dialog")
        x, y, width, height = self.dialog()[1] if crop == "dialog" else crop
        image = screen.crop(tuple(side * SCALE for side in (x, y, x + width, y + height)))
        if "width" in self.shot:
            wide = self.shot["width"] * SCALE
            image = image.resize((wide, round(image.height * wide / image.width)), Image.LANCZOS)
        return image if self.shot.get("photo") else image.quantize(256, dither=Image.Dither.NONE)


def is_same(path, image):
    from PIL import Image, ImageChops

    if not path.exists():
        return False
    before = Image.open(path)
    if before.size != image.size:
        return False
    difference = ImageChops.difference(before.convert("RGB"), image.convert("RGB")).convert("L")
    return sum(difference.histogram()[24:]) <= SAME


def take(name, lang, everything, display, program, debug):
    shot = everything["shot"][name]
    Session.files = [f"{track['artist']} - {track['title']}.mp3" for track in everything["track"]]
    with Session(shot, everything["settings"], lang, display, program) as session:
        try:
            for step in shot.get("steps", []):
                session.step(step)
            if not shot.get("keep_mouse"):
                session.run("xdotool", "mousemove", SCREEN[0] * SCALE - 1, SCREEN[1] * SCALE - 1)
            time.sleep(shot.get("wait", 0.8))
            image = session.picture()
        finally:
            if debug:
                debug.mkdir(parents=True, exist_ok=True)
                session.run("import", "-window", "root", "-resize", "50%", debug / f"{lang}-{name}.png", check=False)
                shutil.copy(session.home / "log", debug / f"{lang}-{name}.log")
    path = PICTURES / lang / f"{name}.png"
    if is_same(path, image):
        return "the same"
    path.parent.mkdir(parents=True, exist_ok=True)
    data = io.BytesIO()
    image.save(data, "PNG", optimize=True)
    path.write_bytes(data.getvalue())
    return f"{image.width}x{image.height}, {len(data.getvalue()) // 1024} KB"


def take_all(names, langs, debug):
    everything = load()
    program = os.environ.get("PROGRAM")
    if not program:
        subprocess.run(["cargo", "build", "--quiet"], cwd=APP, check=True)
        program = APP / "target" / "debug" / "power-llama"
    compose(everything["track"])
    displays = list(range(FIRST_DISPLAY, FIRST_DISPLAY + WORKERS))
    failed = 0

    def run(job):
        display = displays.pop()
        try:
            return take(*job, everything, display, Path(program).resolve(), debug)
        finally:
            displays.append(display)

    with concurrent.futures.ThreadPoolExecutor(WORKERS) as pool:
        jobs = {pool.submit(run, (name, lang)): f"{lang}/{name}" for lang in langs for name in names}
        for future in concurrent.futures.as_completed(jobs):
            try:
                print(f"{jobs[future]}: {future.result()}", flush=True)
            except (SystemExit, Exception) as error:
                failed += 1
                print(f"{jobs[future]}: FAILED: {error}", flush=True)
    return 1 if failed else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    parser.add_argument("action", choices=["take", "check", "list"])
    parser.add_argument("names", nargs="*")
    parser.add_argument("--lang", help="separated by commas; all by default")
    parser.add_argument("--debug", type=Path, metavar="FOLDER", help="also keeps the whole screens there, in points")
    options = parser.parse_args()
    if options.action == "check":
        return check()
    shots = load()["shot"]
    if options.action == "list":
        pages = shown()
        print("\n".join(f"{name}: {', '.join(pages.get(name, ['nowhere']))}" for name in shots))
        return 0
    unknown = [name for name in options.names if name not in shots]
    if unknown:
        parser.error("no such shot: " + ", ".join(unknown))
    langs = options.lang.split(",") if options.lang else languages()
    return take_all(options.names or list(shots), langs, options.debug)


if __name__ == "__main__":
    sys.exit(main())
