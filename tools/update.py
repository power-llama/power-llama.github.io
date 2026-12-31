#!/usr/bin/env python3
"""Asks GitHub for what the pages list: the last release, and the plugins.

    tools/update.py

Writes data/release.json and data/catalog.json. The workflow runs it before each publication, so the copies that
are in Git only serve to see the site at home. GITHUB_TOKEN is used if it is set: GitHub limits the
requests of the others.
"""

import json
import os
import urllib.request
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
RELEASE = "https://api.github.com/repos/power-llama/power-llama/releases/latest"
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


release = ask(RELEASE)
write("release.json", {
    "version": release["tag_name"].removeprefix("v"),
    "date": release["published_at"],
    # In bytes.
    "files": {asset["name"]: asset["size"] for asset in release["assets"]},
})
write("catalog.json", ask(CATALOG))
