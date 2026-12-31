#!/usr/bin/env python3
"""Asks GitHub for what the pages list: the last release, the test version that follows it, and the plugins.

    tools/update.py

Writes data/release.json, data/test.json and data/catalog.json. The workflow runs it before each publication, so the copies that
are in Git only serve to see the site at home. GITHUB_TOKEN is used if it is set: GitHub limits the
requests of the others.
"""

import json
import os
import re
import urllib.request
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
RELEASES = "https://api.github.com/repos/power-llama/power-llama/releases"
CATALOG = "https://raw.githubusercontent.com/power-llama/plugins/main/catalog.json"


def ask(address):
    request = urllib.request.Request(address, headers={"User-Agent": "power-llama-site"})
    token = os.environ.get("GITHUB_TOKEN")
    if token and address.startswith("https://api.github.com/"):
        request.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(request, timeout=30) as answer:
        return json.load(answer)


def write(name, data):
    (DATA / name).write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def about(release):
    return {
        "version": release["tag_name"].removeprefix("v"),
        "date": release["published_at"],
        # In bytes.
        "files": {asset["name"]: asset["size"] for asset in release["assets"]},
    }


def order(release):
    """1.0.0-beta1, 1.0.0-beta2, 1.0.0-rc1, then 1.0.0. None for another kind of tag."""
    found = re.fullmatch(r"v(\d+)\.(\d+)\.(\d+)(?:-((?:beta|rc)[1-9]))?", release["tag_name"])
    return found and (*map(int, found.group(1, 2, 3)), found[4] or "z")


stable = ask(f"{RELEASES}/latest")
write("release.json", about(stable))
# Only one that comes after the stable version: nobody has to test the others any more.
tests = [release for release in ask(f"{RELEASES}?per_page=20") if release["prerelease"] and order(release)]
tests = [release for release in tests if order(release) > order(stable)]
write("test.json", about(max(tests, key=order)) if tests else {})
write("catalog.json", ask(CATALOG))
