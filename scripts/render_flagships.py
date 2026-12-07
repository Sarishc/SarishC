#!/usr/bin/env python3
"""Render the flagship product cards: a real capture in a branded frame.

    python3 scripts/render_flagships.py

Each card is rendered in four variants, served by <picture> in the README:
  <slug>-card-{dark,light}.jpg          1000x500, desktop column
  <slug>-card-{dark,light}-mobile.jpg   600x640, stacked layout for phones

Needs a Chromium binary (set CHROME=/path/to/chrome) and ffmpeg for the JPEG
encode. Every visual is a real capture; nothing is mocked:
  src/heliox-dashboard.jpg  Heliox AI public demo mode (sample data, labelled on the card)
  src/agentready-home.jpg   agentreadyai.app public homepage
  DARWIN_EVAL_LINES         verbatim lines from `make hypothesis-eval` / `make memory-eval`
                            run locally on darwin-ux @ a36d978 on 2026-12-06 (fake LLM provider)
"""
from __future__ import annotations

import html
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from brand import DARK, LIGHT, PROJECT  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "assets" / "products" / "src"
OUT = ROOT / "assets" / "products"

# Verbatim output (trimmed to the summary lines) of the darwin-ux evaluation run.
DARWIN_EVAL_LINES = [
    ("cmd", "$ make hypothesis-eval"),
    ("dim", "golden: 18 cases   hypothesis.v1   provider: fake"),
    ("ok", "ok   prompt_injection_treated_as_data   succeeded"),
    ("ok", "ok   unknown_evidence_chunk   grounding_failed"),
    ("ok", "ok   malformed_not_json   invalid_output/not_json"),
    ("ok", "ok   provider_timeout   provider_error/timeout"),
    ("hi", "cases_meeting_all_expectations   18/18  (1.000)"),
    ("hi", "failure_handling                 13/13  (1.000)"),
    ("hi", "component_accuracy                5/5  (1.000)"),
    ("cmd", "$ make memory-eval"),
    ("dim", "golden: 26 queries   k=5"),
    ("dim", "config    chunks   P@k     R@k     MRR"),
    ("txt", "standard     149   0.469   0.885   0.626"),
]

CARDS = [
    {
        "slug": "heliox",
        "name": "Heliox AI",
        "status": "LIVE · DEMO MODE",
        "status_kind": "live",
        "tag": "GPU cost intelligence for ML teams",
        "facts": ["Busy vs. allocated GPU-hours from a K8s agent", "AWS · GCP · Azure billing in one engine",
                  "Every metric can explain its own formula"],
        "chips": ["FastAPI", "Next.js", "PostgreSQL", "Terraform"],
        "url": "heliox-ai.vercel.app",
        "shot": "heliox-dashboard.jpg",
        "caption": "Public demo mode · sample data, not customer data",
        "accent": PROJECT["Heliox AI"],
    },
    {
        "slug": "agentready",
        "name": "AgentReady",
        "status": "LIVE",
        "status_kind": "live",
        "tag": "How AI assistants see, cite and rank your brand",
        "facts": ["Same prompts across five AI engines", "Durable scans that finish as partial, not failed",
                  "Multi-tenant SaaS with Stripe billing"],
        "chips": ["Next.js", "tRPC", "Prisma", "Clerk"],
        "url": "agentreadyai.app",
        "shot": "agentready-home.jpg",
        "caption": "Public homepage · agentreadyai.app",
        "accent": PROJECT["AgentReady"],
    },
    {
        "slug": "darwinux",
        "name": "DarwinUX",
        "status": "OPEN SOURCE · RESEARCH",
        "status_kind": "oss",
        "tag": "Software that proposes its own UX fixes, behind human gates",
        "facts": ["Bounded LangGraph research graph", "AI writes specs, never source code",
                  "Golden-set evals at every stage"],
        "chips": ["Python", "LangGraph", "pgvector", "Next.js"],
        "url": "darwin-ux · local evaluation run",
        "terminal": DARWIN_EVAL_LINES,
        "caption": "Real output · local run 2026-12-06 · deterministic fake LLM provider",
        "accent": PROJECT["DarwinUX"],
    },
]

CSS = """
*{{box-sizing:border-box;margin:0}}
body{{width:{W}px;height:{H}px;background:{bg0};font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Inter,Helvetica,Arial,sans-serif;-webkit-font-smoothing:antialiased}}
.card{{position:relative;width:{W}px;height:{H}px;border-radius:18px;overflow:hidden;border:1px solid {line};
  background:radial-gradient(120% 90% at 85% 10%,{accent}{glow},transparent 60%),linear-gradient(135deg,{bg0},{bg1});display:flex;flex-direction:{dir}}}
.grid{{position:absolute;inset:0;background-image:linear-gradient({grid} 1px,transparent 1px),linear-gradient(90deg,{grid} 1px,transparent 1px);background-size:24px 24px;opacity:.55}}
.l{{position:relative;{lsize};padding:{lpad};display:flex;flex-direction:column}}
.pill{{align-self:flex-start;font:600 {pill}px ui-monospace,SFMono-Regular,Menlo,monospace;letter-spacing:.12em;color:{pc};border:1px solid {pc}88;border-radius:99px;padding:5px 11px 5px 9px;display:flex;align-items:center;gap:7px}}
.pill i{{width:7px;height:7px;border-radius:50%;background:{pc};box-shadow:0 0 0 3px {pc}33}}
h1{{color:{text};font-size:{h1}px;letter-spacing:-1px;margin:{h1m}}}
.tag{{color:{sub};font-size:{tag}px;line-height:1.35}}
ul{{list-style:none;padding:0;margin:22px 0 0;display:{ul}}}
li{{color:{sub};font-size:14px;line-height:1.3;margin:0 0 11px;padding-left:18px;position:relative}}
li:before{{content:"";position:absolute;left:0;top:6px;width:7px;height:7px;border-radius:2px;background:{accent}}}
.chips{{margin-top:auto;display:flex;flex-wrap:wrap;gap:7px}}
.chips span{{font:{chip}px ui-monospace,SFMono-Regular,Menlo,monospace;color:{sub};border:1px solid {line};background:{panel2};border-radius:99px;padding:5px 10px}}
.r{{position:relative;flex:1;padding:{rpad};display:flex;flex-direction:column;min-height:0}}
.win{{flex:1;border-radius:12px;overflow:hidden;border:1px solid {line};background:{panel};box-shadow:0 30px 60px -24px {shadow},0 0 0 1px {accent}22}}
.bar{{height:30px;display:flex;align-items:center;gap:7px;padding:0 12px;border-bottom:1px solid {line};background:{panel2}}}
.bar b{{width:9px;height:9px;border-radius:50%;background:{line}}}
.bar span{{margin-left:10px;flex:1;max-width:280px;height:18px;border-radius:6px;background:{bg0};border:1px solid {line};font:11px ui-monospace,Menlo,monospace;color:{muted};display:flex;align-items:center;padding:0 9px;white-space:nowrap;overflow:hidden}}
.shot{{height:calc(100% - 30px);background:url("{shot}") top left/cover no-repeat}}
pre{{height:calc(100% - 30px);padding:14px 16px;background:#0B0F17;font:{term}px/1.55 ui-monospace,SFMono-Regular,Menlo,monospace;color:#C2CAD6;white-space:pre;overflow:hidden}}
pre .cmd{{color:#F4F6FA;font-weight:600}} pre .dim{{color:#8A94A6}} pre .ok{{color:#34D399}} pre .hi{{color:#A7F3D0;font-weight:600}}
.cap{{margin-top:10px;font:{cap}px ui-monospace,SFMono-Regular,Menlo,monospace;color:{muted}}}
"""

LAYOUT = {
    "desktop": dict(W=1000, H=500, dir="row", lsize="width:368px", lpad="34px 0 30px 34px", pill=11, h1=38,
                    h1m="18px 0 6px", tag=16, ul="block", chip=12, rpad="34px 34px 30px 8px", cap=11.5, term=13),
    "mobile": dict(W=600, H=640, dir="column", lsize="width:100%", lpad="30px 30px 0 30px", pill=14, h1=44,
                   h1m="16px 0 6px", tag=21, ul="none", chip=15, rpad="20px 30px 26px 30px", cap=15, term=15.5),
}


def chrome() -> str:
    cands = [os.environ.get("CHROME", ""), shutil.which("chromium") or "", shutil.which("google-chrome") or "",
             str(Path.home() / "Library/Caches/ms-playwright/chromium-1208/chrome-mac-arm64/"
                 "Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing")]
    for c in cands:
        if c and Path(c).exists():
            return c
    sys.exit("Chromium not found; set CHROME=/path/to/chrome")


def page(card: dict, theme: str, layout: str) -> str:
    c = DARK if theme == "dark" else LIGHT
    lay = LAYOUT[layout]
    pc = c["emerald"] if card["status_kind"] == "live" else (card["accent"] if theme == "dark" else c["indigo"])
    css = CSS.format(**c, **lay, accent=card["accent"], glow="22" if theme == "dark" else "18", pc=pc,
                     shadow="#000c" if theme == "dark" else "#0f172a33",
                     shot=(SRC / card["shot"]).as_uri() if "shot" in card else "")
    if "terminal" in card:
        body = "<pre>" + "\n".join(f'<span class="{k}">{html.escape(t)}</span>' for k, t in card["terminal"]) + "</pre>"
    else:
        body = '<div class="shot"></div>'
    chips = "".join(f"<span>{x}</span>" for x in card["chips"])
    facts = "".join(f"<li>{f}</li>" for f in card["facts"])
    left = (f'<div class="l"><div class="pill"><i></i>{card["status"]}</div><h1>{card["name"]}</h1>'
            f'<div class="tag">{card["tag"]}</div><ul>{facts}</ul>'
            + (f'<div class="chips">{chips}</div>' if layout == "desktop" else "") + "</div>")
    right = (f'<div class="r"><div class="win"><div class="bar"><b></b><b></b><b></b><span>{card["url"]}</span></div>'
             f'{body}</div><div class="cap">{card["caption"]}</div></div>')
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head>'
            f'<body><div class="card"><div class="grid"></div>{left}{right}</div></body></html>')


def main() -> None:
    exe = chrome()
    with tempfile.TemporaryDirectory() as tmp:
        for card in CARDS:
            for theme in ("dark", "light"):
                for layout in ("desktop", "mobile"):
                    lay = LAYOUT[layout]
                    name = f"{card['slug']}-card-{theme}" + ("-mobile" if layout == "mobile" else "")
                    src = Path(tmp) / f"{name}.html"
                    src.write_text(page(card, theme, layout), encoding="utf-8")
                    # headless viewports are shorter than --window-size: render tall, then crop @2x
                    png = Path(tmp) / f"{name}.png"
                    subprocess.run([exe, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                                    "--allow-file-access-from-files", f"--window-size={lay['W']},{lay['H'] + 200}",
                                    "--force-device-scale-factor=2", "--virtual-time-budget=2000",
                                    f"--screenshot={png}", src.as_uri()], check=True, capture_output=True)
                    out = OUT / f"{name}.jpg"
                    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(png), "-vf",
                                    f"crop={lay['W'] * 2}:{lay['H'] * 2}:0:0", "-q:v", "4", str(out)], check=True)
                    print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
