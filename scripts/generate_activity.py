#!/usr/bin/env python3
"""Build the live activity cards from public GitHub data.

    GITHUB_TOKEN=... python3 scripts/generate_activity.py   # token optional locally

Outputs (deterministic: no generation timestamp, so unchanged data -> no diff):
  assets/activity/activity.json
  assets/activity/shipping-{dark,light}.svg   latest meaningful commits
  assets/activity/languages-{dark,light}.svg  language mix, last 12 months

Rules (see docs/maintenance.md):
  * public, non-fork repos owned by USER only; the profile repo itself is excluded,
    so asset-refresh commits never count as activity
  * "meaningful" = conventional feat/fix/perf/refactor/security commits, or a
    squash-merged pull request "(#n)"; chores, docs/readme/license/metadata changes and merges are ignored
  * newest first, at most PER_REPO items per repo
  * nothing private is read; every item links to its public commit
"""
from __future__ import annotations

import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from brand import DARK, LIGHT, MONO, SANS, esc, panel_bg, svg_open, text_w  # noqa: E402

USER = os.environ.get("PROFILE_USER", "Sarishc")
EXCLUDE = {"sarishc"}  # the profile repo
FEED_SIZE = 6
PER_REPO = 2
WINDOW_DAYS = 365
OUT = Path(__file__).resolve().parent.parent / "assets" / "activity"
MEANINGFUL = re.compile(r"^(feat|fix|perf|refactor|security)(\([^)]*\))?!?:|\(#\d+\)\s*$", re.I)
NOISE = re.compile(r"\b(readme|docs?|document|documented|documentation|licen[cs]e|licensing|instructions|typo|metadata|topics|badges?)\b", re.I)
LANG_COLORS = ["#818CF8", "#22D3EE", "#34D399", "#FBBF24", "#F472B6", "#A78BFA", "#94A3B8"]


def api(path: str):
    req = urllib.request.Request(f"https://api.github.com/{path}", headers={
        "Accept": "application/vnd.github+json", "User-Agent": "profile-activity-builder"})
    tok = os.environ.get("GITHUB_TOKEN")
    if tok:
        req.add_header("Authorization", f"Bearer {tok}")
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 409:  # empty repository has no commits
            return []
        raise


def collect() -> dict:
    since = datetime.now(timezone.utc) - timedelta(days=WINDOW_DAYS)
    repos = [r for r in api(f"users/{USER}/repos?per_page=100&type=owner&sort=pushed")
             if not r["fork"] and not r["private"] and r["name"].lower() not in EXCLUDE
             and datetime.fromisoformat(r["pushed_at"].replace("Z", "+00:00")) >= since]
    items, langs = [], {}
    for r in repos:
        name = r["name"]
        for c in api(f"repos/{USER}/{name}/commits?author={USER}&per_page=40&since={since:%Y-%m-%dT%H:%M:%SZ}"):
            subject = c["commit"]["message"].splitlines()[0].strip()
            if MEANINGFUL.search(subject) and not NOISE.search(subject) and not subject.lower().startswith("merge"):
                items.append({"repo": name, "date": c["commit"]["author"]["date"][:10],
                              "subject": subject, "url": c["html_url"]})
        for lang, n in api(f"repos/{USER}/{name}/languages").items():
            langs[lang] = langs.get(lang, 0) + n
    items.sort(key=lambda i: (i["date"], i["repo"], i["subject"]), reverse=True)
    total = sum(langs.values()) or 1
    ranked = sorted(langs.items(), key=lambda kv: -kv[1])
    mix = [{"language": k, "share": round(v / total, 4)} for k, v in ranked[:6]]
    rest = round(1 - sum(m["share"] for m in mix), 4)
    if rest > 0.0005:
        mix.append({"language": "Other", "share": rest})
    return {"user": USER, "window_days": WINDOW_DAYS, "repos_counted": sorted(r["name"] for r in repos),
            "shipping": capped(items), "languages": mix}


def capped(items: list[dict]) -> list[dict]:
    """Newest first, at most PER_REPO items per repo, so one busy repo can't hide the rest."""
    seen: dict[str, int] = {}
    out = []
    for i in items:
        if seen.get(i["repo"], 0) < PER_REPO:
            seen[i["repo"]] = seen.get(i["repo"], 0) + 1
            out.append(i)
    return out[:FEED_SIZE]


def short_repo(name: str) -> str:
    return {"Engram-A-Universal-Memory-Layer-for-LLMs": "Engram", "darwin-ux": "DarwinUX",
            "Heliox-AI": "Heliox AI", "Continuum-AI-Mobile-Application-": "Continuum AI",
            "Continuum-AI": "Continuum AI"}.get(name, name if len(name) <= 22 else name[:21] + "…")


def shipping_svg(data: dict, c: dict) -> str:
    rows = data["shipping"]
    W, rh = 1000, 44
    H = 76 + rh * max(len(rows), 1) + 18
    css = ".live{animation:b 2.4s ease-in-out infinite}@keyframes b{50%{opacity:.3}}"
    s = svg_open(W, H, "Recently shipped", "; ".join(f'{r["date"]} {short_repo(r["repo"])}: {r["subject"]}' for r in rows), css)
    s += panel_bg(W, H, c, r=16, grid=False)
    s += (f'<circle cx="34" cy="38" r="4.5" fill="{c["emerald"]}" class="live"/>'
          f'<text x="48" y="43" font-family="{MONO}" font-size="12.5" letter-spacing="1.5" fill="{c["muted"]}">RECENTLY SHIPPED · PUBLIC REPOS · AUTO-UPDATED</text>')
    if not rows:
        s += f'<text x="34" y="100" font-family="{SANS}" font-size="15" fill="{c["muted"]}">No public changes in the last {WINDOW_DAYS} days.</text>'
    for i, r in enumerate(rows):
        y = 70 + i * rh
        repo = short_repo(r["repo"])
        rw = text_w(repo, 11.5, True) + 20
        msg = r["subject"]
        maxc = int((W - 34 - 150 - rw - 40) / (14 * 0.53))
        if len(msg) > maxc:
            msg = msg[: maxc - 1].rstrip() + "…"
        s += (f'<path d="M34 {y} H{W - 34}" stroke="{c["grid"]}"/>'
              f'<text x="34" y="{y + 27}" font-family="{MONO}" font-size="12.5" fill="{c["muted"]}">{r["date"]}</text>'
              f'<rect x="150" y="{y + 11}" width="{rw:.1f}" height="22" rx="11" fill="none" stroke="{c["indigo"]}" stroke-opacity="0.55"/>'
              f'<text x="160" y="{y + 26}" font-family="{MONO}" font-size="11.5" fill="{c["indigo"]}">{esc(repo)}</text>'
              f'<text x="{150 + rw + 14:.1f}" y="{y + 27}" font-family="{SANS}" font-size="14" fill="{c["text"]}">{esc(msg)}</text>')
    return s + "</svg>\n"


def languages_svg(data: dict, c: dict) -> str:
    mix = data["languages"]
    W, H = 1000, 150
    s = svg_open(W, H, "Language mix across public repos, last 12 months",
                 ", ".join(f'{m["language"]} {m["share"]:.0%}' for m in mix))
    s += panel_bg(W, H, c, r=16, grid=False)
    s += f'<text x="34" y="43" font-family="{MONO}" font-size="12.5" letter-spacing="1.5" fill="{c["muted"]}">LANGUAGE MIX · PUBLIC REPOS · LAST 12 MONTHS</text>'
    x, bw = 34.0, W - 68
    s += f'<clipPath id="bar"><rect x="34" y="62" width="{bw}" height="12" rx="6"/></clipPath><g clip-path="url(#bar)">'
    for i, m in enumerate(mix):
        w = bw * m["share"]
        s += f'<rect x="{x:.1f}" y="62" width="{w + 0.5:.1f}" height="12" fill="{LANG_COLORS[i % len(LANG_COLORS)]}"/>'
        x += w
    s += "</g>"
    lx = 34.0
    for i, m in enumerate(mix):
        label = f'{m["language"]} {m["share"] * 100:.1f}%'
        s += (f'<circle cx="{lx + 5:.1f}" cy="108" r="5" fill="{LANG_COLORS[i % len(LANG_COLORS)]}"/>'
              f'<text x="{lx + 16:.1f}" y="113" font-family="{SANS}" font-size="13.5" fill="{c["sub"]}">{esc(label)}</text>')
        lx += 16 + text_w(label, 13.5) + 26
    return s + "</svg>\n"


def main() -> None:
    data = collect()
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "activity.json").write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    for theme, c in (("dark", DARK), ("light", LIGHT)):
        (OUT / f"shipping-{theme}.svg").write_text(shipping_svg(data, c), encoding="utf-8")
        (OUT / f"languages-{theme}.svg").write_text(languages_svg(data, c), encoding="utf-8")
    print(f"{len(data['shipping'])} shipped items from {len(data['repos_counted'])} repos")


if __name__ == "__main__":
    main()
