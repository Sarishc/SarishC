#!/usr/bin/env python3
"""Build the live activity cards from public GitHub data.

    GITHUB_TOKEN=... python3 scripts/generate_activity.py   # token optional locally

Outputs (deterministic: no generation timestamp, so unchanged data -> no diff):
  assets/activity/activity.json
  assets/activity/shipping-{dark,light}[-mobile].svg   latest meaningful changes
  README.md, between the activity markers: the same list as linked Markdown text
  assets/activity/languages-{dark,light}.svg  language mix, last 12 months

Rules (see docs/maintenance.md):
  * only the public repos featured on the profile (FEATURED); the profile repo itself
    is never read, so asset-refresh commits never count as activity
  * "meaningful" = published releases, squash-merged pull requests "(#n)", and
    conventional feat/fix/perf/refactor/security/test commits; chores, CI, docs,
    readme/license/metadata changes and merges are ignored
  * "test" items mean tests were added or changed, not that a suite passed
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
FEATURED = {"Heliox-AI", "darwin-ux", "Engram-A-Universal-Memory-Layer-for-LLMs", "ContextOS", "DeltaIQ",
            "Forge-AI", "NOVA-Voice-AI", "Trackwise", "Real-Time-Video-Streaming-Analytics-Lakehouse"}
FEED_SIZE = 6
PER_REPO = 2
WINDOW_DAYS = 365
OUT = Path(__file__).resolve().parent.parent / "assets" / "activity"
CONVENTIONAL = re.compile(r"^(feat|fix|perf|refactor|security|test)(\([^)]*\))?!?:\s*", re.I)
SKIP = re.compile(r"^(ci|chore|build|docs|style|revert|wip)(\([^)]*\))?!?:", re.I)
PR_REF = re.compile(r"\s*\(#(\d+)\)\s*$")
KIND = {"feat": "feature", "fix": "fix", "perf": "performance", "refactor": "refactor", "security": "security",
        "test": "tests", "pr": "merged PR", "release": "release"}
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
             if not r["fork"] and not r["private"] and r["name"] in FEATURED
             and datetime.fromisoformat(r["pushed_at"].replace("Z", "+00:00")) >= since]
    items, langs = [], {}
    for r in repos:
        name = r["name"]
        for c in api(f"repos/{USER}/{name}/commits?author={USER}&per_page=40&since={since:%Y-%m-%dT%H:%M:%SZ}"):
            item = classify(c["commit"]["message"].splitlines()[0].strip())
            if item:
                items.append({"repo": name, "date": c["commit"]["author"]["date"][:10], **item, "url": c["html_url"]})
        for rel in api(f"repos/{USER}/{name}/releases?per_page=10"):
            if not rel.get("draft") and rel.get("published_at", "")[:10] >= f"{since:%Y-%m-%d}":
                items.append({"repo": name, "date": rel["published_at"][:10], "kind": "release",
                              "subject": tidy(rel.get("name") or rel["tag_name"]), "url": rel["html_url"]})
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


def tidy(text: str) -> str:
    text = re.sub(r"\s*\((step|phase)\s+[\w.-]+\)", "", text, flags=re.I).strip()
    return text[:1].upper() + text[1:]


def classify(subject: str) -> dict | None:
    """Turn a commit subject into a feed item, or None if it is not a shipped change."""
    if subject.lower().startswith("merge") or NOISE.search(subject) or SKIP.match(subject):
        return None
    pr = PR_REF.search(subject)
    m = CONVENTIONAL.match(subject)
    if not (pr or m):
        return None
    kind = m.group(1).lower() if m else "pr"
    text = PR_REF.sub("", subject)
    text = CONVENTIONAL.sub("", text)
    return {"kind": KIND[kind], "subject": tidy(text), "pr": int(pr.group(1)) if pr else None}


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
    tag_x = 150
    H = 76 + rh * max(len(rows), 1) + 18
    css = ".live{animation:b 2.4s ease-in-out infinite}@keyframes b{50%{opacity:.3}}"
    s = svg_open(W, H, "Recently shipped", describe(rows), css)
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
        kind = r.get("kind", "")
        kw = text_w(kind, 11.5, True)
        maxc = int((W - 34 - 150 - rw - kw - 60) / (14 * 0.53))
        if len(msg) > maxc:
            msg = msg[: maxc - 1].rstrip() + "…"
        s += (f'<path d="M34 {y} H{W - 34}" stroke="{c["grid"]}"/>'
              f'<text x="34" y="{y + 27}" font-family="{MONO}" font-size="12.5" fill="{c["muted"]}">{r["date"]}</text>'
              f'<rect x="150" y="{y + 11}" width="{rw:.1f}" height="22" rx="11" fill="none" stroke="{c["indigo"]}" stroke-opacity="0.55"/>'
              f'<text x="160" y="{y + 26}" font-family="{MONO}" font-size="11.5" fill="{c["indigo"]}">{esc(repo)}</text>'
              f'<text x="{150 + rw + 14:.1f}" y="{y + 26}" font-family="{MONO}" font-size="11.5" fill="{c["emerald"]}">{esc(kind)}</text>'
              f'<text x="{150 + rw + kw + 30:.1f}" y="{y + 27}" font-family="{SANS}" font-size="14" fill="{c["text"]}">{esc(msg)}</text>')
    return s + "</svg>\n"


def describe(rows: list[dict]) -> str:
    return "; ".join(f'{r["date"]} {short_repo(r["repo"])} {r.get("kind", "")}: {r["subject"]}' for r in rows)


def wrap(text: str, maxc: int, lines: int = 2) -> list[str]:
    words, out, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + (1 if cur else 0) > maxc:
            out.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    out.append(cur)
    if len(out) > lines:
        out = out[:lines]
        out[-1] = out[-1][: maxc - 1].rstrip() + "…"
    return out


def shipping_mobile_svg(data: dict, c: dict) -> str:
    rows = data["shipping"]
    W = 600
    blocks = [wrap(r["subject"], 40) for r in rows]
    H = 84 + sum(52 + 30 * len(b) for b in blocks) + 10
    css = ".live{animation:b 2.4s ease-in-out infinite}@keyframes b{50%{opacity:.3}}"
    s = svg_open(W, H, "Recently shipped", describe(rows), css)
    s += panel_bg(W, H, c, r=16, grid=False)
    s += (f'<circle cx="32" cy="44" r="6" fill="{c["emerald"]}" class="live"/>'
          f'<text x="48" y="51" font-family="{MONO}" font-size="18" letter-spacing="1.5" fill="{c["muted"]}">RECENTLY SHIPPED</text>')
    if not rows:
        s += f'<text x="32" y="110" font-family="{SANS}" font-size="20" fill="{c["muted"]}">No public changes in the last {WINDOW_DAYS} days.</text>'
    y = 78
    for r, lines in zip(rows, blocks):
        repo = short_repo(r["repo"])
        rw = text_w(repo, 16, True) + 24
        s += (f'<path d="M32 {y} H{W - 32}" stroke="{c["grid"]}"/>'
              f'<text x="32" y="{y + 36}" font-family="{MONO}" font-size="16" fill="{c["muted"]}">{r["date"]}</text>'
              f'<rect x="160" y="{y + 15}" width="{rw:.1f}" height="30" rx="15" fill="none" stroke="{c["indigo"]}" stroke-opacity="0.55"/>'
              f'<text x="172" y="{y + 36}" font-family="{MONO}" font-size="16" fill="{c["indigo"]}">{esc(repo)}</text>'
              f'<text x="{160 + rw + 14:.1f}" y="{y + 36}" font-family="{MONO}" font-size="16" fill="{c["emerald"]}">{esc(r.get("kind", ""))}</text>')
        for j, ln in enumerate(lines):
            s += f'<text x="32" y="{y + 74 + j * 30}" font-family="{SANS}" font-size="21" fill="{c["text"]}">{esc(ln)}</text>'
        y += 52 + 30 * len(lines)
    return s + "</svg>\n"


def markdown(data: dict) -> str:
    rows = [f'- `{r["date"]}` **{short_repo(r["repo"])}** · {r.get("kind", "")}: [{r["subject"]}]({r["url"]})'
            for r in data["shipping"]]
    return "\n".join(rows) or "- No public changes in the last year."


def update_readme(data: dict) -> None:
    readme = OUT.parent.parent / "README.md"
    start, end = "<!-- activity:start -->", "<!-- activity:end -->"
    text = readme.read_text(encoding="utf-8")
    if start in text and end in text:
        head, rest = text.split(start, 1)
        _, tail = rest.split(end, 1)
        readme.write_text(f"{head}{start}\n{markdown(data)}\n{end}{tail}", encoding="utf-8")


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
        (OUT / f"shipping-{theme}-mobile.svg").write_text(shipping_mobile_svg(data, c), encoding="utf-8")
        (OUT / f"languages-{theme}.svg").write_text(languages_svg(data, c), encoding="utf-8")
    update_readme(data)
    print(f"{len(data['shipping'])} shipped items from {len(data['repos_counted'])} repos")


if __name__ == "__main__":
    main()
