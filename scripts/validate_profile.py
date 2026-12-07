#!/usr/bin/env python3
"""Offline checks for the profile README and its assets. Exit 1 on any failure.

    python3 scripts/validate_profile.py

1. every SVG parses as XML and has a <title> (screen-reader name)
2. every local file the README references exists
3. every <img> in the README has non-empty alt text
4. every in-page #anchor link points at an anchor that exists
5. no tracked text file looks like it contains a credential
6. reports the README's visible word count (prose budget, informational)
"""
from __future__ import annotations

import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
SECRET = re.compile(
    r"(gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|sk-(?:ant-|proj-)?[A-Za-z0-9_-]{20,}"
    r"|AKIA[0-9A-Z]{16}|xox[baprs]-[A-Za-z0-9-]{10,}|-----BEGIN [A-Z ]*PRIVATE KEY-----)")


def main() -> int:
    errors: list[str] = []
    for svg in sorted((ROOT / "assets").rglob("*.svg")):
        try:
            root = ET.parse(svg).getroot()
            if root.find("{http://www.w3.org/2000/svg}title") is None:
                errors.append(f"{svg.relative_to(ROOT)}: missing <title>")
        except ET.ParseError as e:
            errors.append(f"{svg.relative_to(ROOT)}: invalid XML ({e})")

    md = README.read_text(encoding="utf-8")
    raw = re.findall(r'(?:src|srcset|href)="([^"]+)"', md) + re.findall(r"\]\(([^)\s]+)\)", md)
    refs = {r.split("#", 1)[0] for r in raw if "://" not in r and not r.startswith(("#", "mailto:"))}
    for ref in sorted(refs - {""}):
        if not (ROOT / ref).exists():
            errors.append(f"README references missing file: {ref}")
    for tag in re.findall(r"<img\b[^>]*>", md):
        alt = re.search(r'alt="([^"]*)"', tag)
        if not alt or not alt.group(1).strip():
            errors.append(f"README <img> without alt text: {tag[:80]}")
    anchors = set(re.findall(r'<a (?:id|name)="([^"]+)"', md))
    anchors |= {re.sub(r"[^\w\- ]", "", h).strip().lower().replace(" ", "-") for h in re.findall(r"^#+ (.+)$", md, re.M)}
    for target in sorted(set(re.findall(r'href="#([^"]+)"', md)) | set(re.findall(r"\]\(#([^)]+)\)", md))):
        if target not in anchors:
            errors.append(f"README links to missing anchor #{target}")

    tracked = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
    for f in tracked:
        p = ROOT / f
        if p.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp", ".gif"} or not p.is_file():
            continue
        if SECRET.search(p.read_text(encoding="utf-8", errors="ignore")):
            errors.append(f"possible credential in {f}")

    visible = re.sub(r"<details>.*?</details>", " ", md, flags=re.S)
    visible = re.sub(r"<[^>]+>|\[([^\]]*)\]\([^)]*\)|`[^`]*`|[#*_|>-]", r" \1 ", visible)
    print(f"README visible words (outside <details>): {len(re.findall(r'[A-Za-z0-9][A-Za-z0-9’\'.+-]*', visible))}")

    for e in errors:
        print("FAIL", e)
    print("OK" if not errors else f"{len(errors)} problem(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
