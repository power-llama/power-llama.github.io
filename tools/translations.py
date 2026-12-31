#!/usr/bin/env python3
"""Checks that the pages of each language are those of the English ones.

    tools/translations.py [LANG...]

Same files, titles with the same anchors, pictures, links, code, tables and settings at the top. With power-llama
(POWER_LLAMA=/path) and i18n (I18N=/path) beside this repository, the names of buttons and pages in **bold** must also be
those that the program shows in this language.
"""

import os
import re
import sys
import tomllib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
APP = Path(os.environ.get("POWER_LLAMA", ROOT.parent / "power-llama"))
I18N = Path(os.environ.get("I18N", ROOT.parent / "i18n"))

# Values that are not texts, at the top of the pages.
SETTINGS = re.compile(r"^[\s-]*(layout|menu_weight|weight|manual|file|id|kind): .*$|^[\s-]*(name|shot): [a-z0-9-]+$", re.M)


def parts(text):
    """What a translation must keep, by kind."""
    _, head, body = text.split("---\n", 2)
    blocks = re.findall(r"^```.*?^```", text, re.M | re.S)
    prose = re.sub(r"^```.*?^```", "", text, flags=re.M | re.S)
    return {
        "settings": [m.group().strip() for m in SETTINGS.finditer(head)],
        "titles": [(len(a), b) for a, b in re.findall(r"^(#+) .*?(\{#[\w-]+\})?$", body, re.M)],
        "pictures": re.findall(r"!\[[^\]]*\]\(([^)]*)\)", prose),
        "links": sorted(re.findall(r"(?<!!)\[[^\]]*\]\(([^)]*)\)", prose)),
        "code": sorted(re.findall(r"`([^`\n]+)`", prose)) + blocks,
        "lines of tables": len(re.findall(r"^\s*\|", prose, re.M)),
        "items of lists": len(re.findall(r"^\s*(?:-|\d+\.) (?!\w+:)", prose, re.M)),
    }


def difference(ours, theirs):
    if not isinstance(ours, list):
        return f"{theirs} instead of {ours}"
    missing, added = Counter(ours) - Counter(theirs), Counter(theirs) - Counter(ours)
    if not missing and not added:
        return "not in the same order"
    return f"missing {list(missing.elements())}, added {list(added.elements())}"


def messages(path):
    if not path.exists():
        return {}
    return dict(re.findall(r"^([a-z][\w-]*) = (.+)$", path.read_text(), re.M))


def plain(text):
    return text.rstrip(".….:： ").replace("\u00a0", " ").replace("\u202f", " ")


def bold(text):
    return Counter(plain(b) for b in re.findall(r"\*\*(.+?)\*\*", text))


def labels(english, translated, source, target):
    """Bold texts that the program translates in another way."""
    names = {}
    for key, value in source.items():
        if key in target:
            names.setdefault(plain(value), set()).add(plain(target[key]))
    theirs = bold(translated)
    return [f"**{name}** is {' or '.join(sorted(names[name]))} in the program"
            for name in bold(english) if name in names and not any(n in theirs for n in names[name])]


def check(lang):
    problems = []
    source, target = messages(APP / "locales/en/main.ftl"), messages(I18N / "locales" / f"{lang}.ftl")
    files = {p.relative_to(CONTENT / "en") for p in (CONTENT / "en").rglob("*.md")}
    for path in sorted(files ^ {p.relative_to(CONTENT / lang) for p in (CONTENT / lang).rglob("*.md")}):
        problems.append(f"{path}: only in {'en' if path in files else lang}")
    for path in sorted(files):
        if not (CONTENT / lang / path).exists():
            continue
        english, translated = (CONTENT / "en" / path).read_text(), (CONTENT / lang / path).read_text()
        ours, theirs = parts(english), parts(translated)
        problems += [f"{path}: {kind}: {difference(ours[kind], theirs[kind])}" for kind in ours if ours[kind] != theirs[kind]]
        problems += [f"{path}: {label}" for label in labels(english, translated, source, target)]
    ours, theirs = ({} if not p.exists() else tomllib.loads(p.read_text())
                    for p in (ROOT / "i18n/en.toml", ROOT / f"i18n/{lang}.toml"))
    for key in ours.keys() | theirs.keys():
        marks = [sorted(re.findall(r"\{\{.*?\}\}", texts.get(key, "missing {{}}"))) for texts in (ours, theirs)]
        if marks[0] != marks[1]:
            problems.append(f"i18n/{lang}.toml: {key}")
    return [f"{lang}/{problem}" for problem in problems]


def main():
    config = tomllib.loads((ROOT / "hugo.toml").read_text())
    langs = sys.argv[1:] or [lang for lang in config["languages"] if lang != "en"]
    problems = [problem for lang in langs for problem in check(lang)]
    print("\n".join(problems) or f"The translations agree: {', '.join(langs)}.")
    if not (APP / "locales/en/main.ftl").exists() or not (I18N / "locales").exists():
        print("The names of the buttons were not compared: no power-llama or i18n beside this repository.")
    return bool(problems)


if __name__ == "__main__":
    sys.exit(main())
