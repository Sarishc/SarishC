#!/usr/bin/env python3
"""Build the static SVG visuals for the profile README (stdlib only).

    python3 scripts/build_assets.py

Every visual ships in light and dark, and wide visuals also ship a mobile
layout. The README picks one with <picture> media queries:
  (max-width: 1011px)        -> *-mobile variant (GitHub's README column < ~700px)
  (prefers-color-scheme: …)  -> light or dark

Text that matters is also written in Markdown in the README; the graphics are
never the only place a fact lives. Design tokens: scripts/brand.py.
"""
from __future__ import annotations

from pathlib import Path

from brand import DARK, LIGHT, MONO, SANS, esc, panel_bg, svg_open, text_w

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / "assets"

# The layers of a product, owned end to end. Lit in sequence in the hero.
LAYERS = [
    ("Interface", "Next.js · React"),
    ("API", "FastAPI · tRPC"),
    ("AI + evals", "LangGraph · golden sets"),
    ("Data", "PostgreSQL · pgvector"),
    ("Infra", "Docker · Terraform"),
]

DARWIN_LOOP = [
    ("Telemetry", "browser SDK", "n"),
    ("Signals", "durable queue", "n"),
    ("Product memory", "pgvector", "n"),
    ("Research graph", "LangGraph", "ai"),
    ("Decision gate", "proceed/review/reject", "gate"),
    ("Candidate spec", "UI-spec mutation", "ai"),
    ("Sandbox eval", "schema · DOM · goldens", "n"),
    ("Experiment", "bounded traffic", "n"),
    ("Human approval", "promote or reject", "human"),
    ("Generation N+1", "or rollback", "n"),
]

HERO_TITLE = "Sarish Chavan, Full-Stack AI Engineer and zero-to-one product builder"
HERO_DESC = ("I build complete AI-native products: interface, API, evaluated AI, data and infrastructure. "
             "Five product layers light up in sequence.")


def defs_accent(c: dict, end: str = "cyan") -> str:
    return (f'<defs><linearGradient id="acc" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{c["indigo"]}"/>'
            f'<stop offset="1" stop-color="{c[end]}"/></linearGradient></defs>')


# --------------------------------------------------------------------------- hero

def hero(c: dict, theme: str) -> str:
    W, H = 1200, 270
    n = len(LAYERS)
    period = 6.0
    css = (f".ly{{animation:ly {period}s ease-in-out infinite}}"
           f"@keyframes ly{{0%,30%,100%{{opacity:0}}10%,20%{{opacity:1}}}}"
           ".blink{animation:b 2.4s ease-in-out infinite}@keyframes b{50%{opacity:.35}}")
    s = svg_open(W, H, HERO_TITLE, HERO_DESC, css) + panel_bg(W, H, c, r=18)
    s += defs_accent(c)
    s += (
        f'<text x="56" y="70" font-family="{MONO}" font-size="13" letter-spacing="3" fill="{c["muted"]}">FULL-STACK AI ENGINEER</text>'
        f'<circle cx="300" cy="65.5" r="4" fill="{c["emerald"]}" class="blink"/>'
        f'<text x="312" y="70" font-family="{MONO}" font-size="12.5" fill="{c["emerald"]}">2 products live</text>'
        f'<text x="53" y="132" font-family="{SANS}" font-size="54" font-weight="700" letter-spacing="-1.6" fill="{c["text"]}">Sarish Chavan</text>'
        f'<text x="55" y="174" font-family="{SANS}" font-size="25" font-weight="650" letter-spacing="-0.4" fill="{c["text"]}">'
        f'AI Engineer &amp; <tspan fill="url(#acc)">0→1</tspan> Product Builder</text>'
        f'<text x="56" y="210" font-family="{SANS}" font-size="16" fill="{c["sub"]}">I build complete AI-native products, from the</text>'
        f'<text x="56" y="232" font-family="{SANS}" font-size="16" fill="{c["sub"]}">data model to the evaluated AI to the infra that ships it.</text>'
    )
    # product stack: every layer owned; a highlight walks the stack top to bottom
    x0, y0, bw, bh, gap = 720, 64, 420, 30, 7
    s += f'<text x="{x0}" y="{y0 - 14}" font-family="{MONO}" font-size="11" letter-spacing="1.5" fill="{c["muted"]}">ONE ENGINEER · EVERY LAYER</text>'
    for i, (name, tech) in enumerate(LAYERS):
        y = y0 + i * (bh + gap)
        s += (
            f'<rect x="{x0}" y="{y}" width="{bw}" height="{bh}" rx="8" fill="{c["panel"]}" stroke="{c["line"]}"/>'
            f'<rect class="ly" style="animation-delay:{i * period / n / 1.6:.2f}s" x="{x0}" y="{y}" width="{bw}" height="{bh}" rx="8" '
            f'fill="none" stroke="url(#acc)" stroke-width="1.6"/>'
            f'<rect x="{x0 + 10}" y="{y + 11}" width="8" height="8" rx="2" fill="{c["indigo"] if i == 2 else c["cyan"]}"/>'
            f'<text x="{x0 + 28}" y="{y + 20}" font-family="{SANS}" font-size="14" font-weight="600" fill="{c["text"]}">{esc(name)}</text>'
            f'<text x="{x0 + bw - 14}" y="{y + 20}" text-anchor="end" font-family="{MONO}" font-size="12" fill="{c["muted"]}">{esc(tech)}</text>'
        )
    return s + "</svg>\n"


def hero_mobile(c: dict, theme: str) -> str:
    W, H = 600, 400
    css = ".blink{animation:b 2.4s ease-in-out infinite}@keyframes b{50%{opacity:.35}}"
    s = svg_open(W, H, HERO_TITLE, HERO_DESC, css) + panel_bg(W, H, c, r=18)
    s += defs_accent(c)
    s += (
        f'<text x="36" y="58" font-family="{MONO}" font-size="16" letter-spacing="2.5" fill="{c["muted"]}">FULL-STACK AI ENGINEER</text>'
        f'<text x="34" y="128" font-family="{SANS}" font-size="56" font-weight="700" letter-spacing="-1.6" fill="{c["text"]}">Sarish Chavan</text>'
        f'<text x="36" y="180" font-family="{SANS}" font-size="30" font-weight="650" letter-spacing="-0.5" fill="{c["text"]}">AI Engineer &amp;</text>'
        f'<text x="36" y="218" font-family="{SANS}" font-size="30" font-weight="650" letter-spacing="-0.5" fill="{c["text"]}">'
        f'<tspan fill="url(#acc)">0→1</tspan> Product Builder</text>'
        f'<text x="36" y="268" font-family="{SANS}" font-size="21" fill="{c["sub"]}">Complete AI-native products, from</text>'
        f'<text x="36" y="296" font-family="{SANS}" font-size="21" fill="{c["sub"]}">data model to evaluated AI to infra.</text>'
    )
    x = 36
    for i, (name, _) in enumerate(LAYERS):
        label = name.split(" ")[0]
        w = 28 + text_w(label, 15, mono=True)
        s += (f'<rect x="{x:.1f}" y="328" width="{w:.1f}" height="34" rx="17" fill="{c["panel2"]}" '
              f'stroke="{c["indigo"] if i == 2 else c["line"]}"/>'
              f'<text x="{x + 14:.1f}" y="350" font-family="{MONO}" font-size="15" fill="{c["sub"]}">{esc(label)}</text>')
        x += w + 8
    s += (f'<circle cx="{x + 10:.1f}" cy="345" r="5" fill="{c["emerald"]}" class="blink"/>')
    return s + "</svg>\n"


# --------------------------------------------------------------------------- DarwinUX loop

def _node(c: dict, x: float, y: float, w: float, h: float, name: str, sub: str, kind: str, fs: float, ss: float) -> str:
    stroke = {"n": c["line"], "ai": c["indigo"], "gate": c["amber"], "human": c["emerald"]}[kind]
    return (
        f'<rect x="{x - w / 2:.1f}" y="{y - h / 2:.1f}" width="{w}" height="{h}" rx="11" fill="{c["panel"]}" stroke="{stroke}" stroke-width="1.5"/>'
        f'<text x="{x:.1f}" y="{y - ss * 0.35:.1f}" text-anchor="middle" font-family="{SANS}" font-size="{fs}" font-weight="700" fill="{c["text"]}">{esc(name)}</text>'
        f'<text x="{x:.1f}" y="{y + ss * 1.25:.1f}" text-anchor="middle" font-family="{MONO}" font-size="{ss}" fill="{c["muted"]}">{esc(sub)}</text>'
    )


def _legend(c: dict, x: float, y: float, size: float) -> str:
    out = ""
    for col, lab in [(c["indigo"], "AI step"), (c["amber"], "decision gate"), (c["emerald"], "human gate")]:
        out += (f'<rect x="{x}" y="{y - size}" width="{size + 2}" height="{size + 2}" rx="4" fill="none" stroke="{col}" stroke-width="1.6"/>'
                f'<text x="{x + size + 10}" y="{y}" font-family="{MONO}" font-size="{size}" fill="{c["muted"]}">{lab}</text>')
        x += size + 34 + text_w(lab, size, True)
    return out


LOOP_TITLE = "DarwinUX evolution loop: evidence-driven, human-gated UI changes"
LOOP_DESC = ("Telemetry, signals, product memory, LangGraph research graph, decision gate, candidate spec, "
             "sandbox evaluation, experiment, human approval, then the next generation or a rollback.")


def darwin_loop(c: dict) -> str:
    W, H = 1000, 400
    css = ".flow{stroke-dasharray:5 9;animation:f 3s linear infinite}@keyframes f{to{stroke-dashoffset:-28}}"
    s = svg_open(W, H, LOOP_TITLE, LOOP_DESC, css) + panel_bg(W, H, c, r=18) + defs_accent(c, "emerald")
    s += f'<text x="34" y="44" font-family="{MONO}" font-size="12.5" letter-spacing="1.5" fill="{c["muted"]}">DARWINUX · THE EVOLUTION LOOP</text>'
    top, bot = 118, 282
    xs = [110, 300, 500, 700, 890]
    loop = (f"M{xs[0]} {top} H{xs[-1]} C{xs[-1] + 70} {top} {xs[-1] + 70} {bot} {xs[-1]} {bot} "
            f"H{xs[0]} C{xs[0] - 70} {bot} {xs[0] - 70} {top} {xs[0]} {top} Z")
    s += f'<path d="{loop}" fill="none" stroke="{c["line"]}" stroke-width="2"/>'
    s += f'<path class="flow" d="{loop}" fill="none" stroke="url(#acc)" stroke-width="2" opacity="0.9"/>'
    for k in range(3):
        s += f'<circle r="4.5" fill="{c["emerald"]}"><animateMotion dur="12s" begin="{k * 4}s" repeatCount="indefinite" path="{loop}"/></circle>'
    pos = [(x, top) for x in xs] + [(x, bot) for x in reversed(xs)]
    for (x, y), (name, sub, kind) in zip(pos, DARWIN_LOOP):
        s += _node(c, x, y, 164, 60, name, sub, kind, 15, 11.5)
    s += _legend(c, 34, H - 28, 12)
    s += (f'<text x="{W - 34}" y="{H - 28}" text-anchor="end" font-family="{MONO}" font-size="12" fill="{c["sub"]}">'
          f'AI never edits source · never ships without approval</text>')
    return s + "</svg>\n"


def darwin_loop_mobile(c: dict) -> str:
    W = 600
    step, top = 74, 96
    H = top + step * len(DARWIN_LOOP) + 70
    css = ".flow{stroke-dasharray:5 9;animation:f 3s linear infinite}@keyframes f{to{stroke-dashoffset:-28}}"
    s = svg_open(W, H, LOOP_TITLE, LOOP_DESC, css) + panel_bg(W, H, c, r=18) + defs_accent(c, "emerald")
    s += f'<text x="32" y="54" font-family="{MONO}" font-size="17" letter-spacing="1.5" fill="{c["muted"]}">DARWINUX · EVOLUTION LOOP</text>'
    cx, nw = 268, 400
    y_first, y_last = top, top + step * (len(DARWIN_LOOP) - 1)
    rx = cx + nw / 2 + 50
    loop = f"M{cx} {y_first} V{y_last} H{rx - 20} Q{rx} {y_last} {rx} {y_last - 20} V{y_first + 20} Q{rx} {y_first} {rx - 20} {y_first} Z"
    s += f'<path d="{loop}" fill="none" stroke="{c["line"]}" stroke-width="2"/>'
    s += f'<path class="flow" d="{loop}" fill="none" stroke="url(#acc)" stroke-width="2"/>'
    for k in range(2):
        s += f'<circle r="5" fill="{c["emerald"]}"><animateMotion dur="10s" begin="{k * 5}s" repeatCount="indefinite" path="{loop}"/></circle>'
    for i, (name, sub, kind) in enumerate(DARWIN_LOOP):
        s += _node(c, cx, top + i * step, nw, 58, name, sub, kind, 21, 15)
    s += _legend(c, 32, H - 26, 15)
    return s + "</svg>\n"


# --------------------------------------------------------------------------- main

def write(rel: str, content: str) -> None:
    p = A / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")


def main() -> None:
    for theme, c in (("dark", DARK), ("light", LIGHT)):
        write(f"hero/hero-{theme}.svg", hero(c, theme))
        write(f"hero/hero-{theme}-mobile.svg", hero_mobile(c, theme))
        write(f"architecture/darwinux-loop-{theme}.svg", darwin_loop(c))
        write(f"architecture/darwinux-loop-{theme}-mobile.svg", darwin_loop_mobile(c))
    print("assets written")


if __name__ == "__main__":
    main()
