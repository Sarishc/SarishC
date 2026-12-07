#!/usr/bin/env python3
"""Render the two flagship product cards (real screenshots in a branded frame).

    python3 scripts/render_flagships.py

Needs a Chromium binary (set CHROME=/path/to/chrome) and ffmpeg for the JPEG
encode. Sources are real captures committed in assets/products/src/:
  heliox-dashboard.jpg  Heliox AI public demo mode — sample data, labelled on the card
  agentready-home.jpg   agentreadyai.app public homepage
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from brand import DARK, PROJECT  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "assets" / "products" / "src"
OUT = ROOT / "assets" / "products"

CARDS = [
    {
        "slug": "heliox",
        "name": "Heliox AI",
        "status": "LIVE",
        "tag": "GPU cost intelligence for ML teams",
        "facts": ["Busy vs. allocated GPU-hours from a K8s agent", "AWS · GCP · Azure billing in one engine",
                  "Every metric can explain its own formula"],
        "chips": ["FastAPI", "Next.js", "Terraform", "Helm"],
        "url": "heliox-ai.vercel.app",
        "shot": "heliox-dashboard.jpg",
        "caption": "Public demo mode · sample data, not customer data",
        "accent": PROJECT["Heliox AI"],
    },
    {
        "slug": "agentready",
        "name": "AgentReady",
        "status": "LIVE",
        "tag": "How AI assistants see, cite and rank your brand",
        "facts": ["Same prompts across five AI engines", "Durable scans that finish as partial, not failed",
                  "Multi-tenant SaaS with Stripe billing"],
        "chips": ["Next.js", "tRPC", "Prisma", "Clerk"],
        "url": "agentreadyai.app",
        "shot": "agentready-home.jpg",
        "caption": "Public homepage · agentreadyai.app",
        "accent": PROJECT["AgentReady"],
    },
]

TEMPLATE = """<!doctype html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0}}
body{{width:1000px;height:500px;background:{bg0};font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Inter,Helvetica,Arial,sans-serif;-webkit-font-smoothing:antialiased}}
.card{{position:relative;width:1000px;height:500px;border-radius:18px;overflow:hidden;border:1px solid {line};
  background:radial-gradient(120% 90% at 85% 10%,{accent}22,transparent 60%),linear-gradient(135deg,{bg0},{bg1});display:flex}}
.grid{{position:absolute;inset:0;background-image:linear-gradient({grid} 1px,transparent 1px),linear-gradient(90deg,{grid} 1px,transparent 1px);background-size:24px 24px;opacity:.55}}
.l{{position:relative;width:368px;padding:34px 0 30px 34px;display:flex;flex-direction:column}}
.pill{{align-self:flex-start;font:600 11px ui-monospace,SFMono-Regular,Menlo,monospace;letter-spacing:.12em;color:{emerald};border:1px solid {emerald}88;border-radius:99px;padding:5px 11px 5px 9px;display:flex;align-items:center;gap:7px}}
.pill i{{width:7px;height:7px;border-radius:50%;background:{emerald};box-shadow:0 0 0 3px {emerald}33}}
h1{{color:{text};font-size:38px;letter-spacing:-1px;margin:18px 0 6px}}
.tag{{color:{muted};font-size:16px;line-height:1.35}}
ul{{list-style:none;padding:0;margin:22px 0 0}}
li{{color:{sub};font-size:14px;line-height:1.3;margin:0 0 11px;padding-left:18px;position:relative}}
li:before{{content:"";position:absolute;left:0;top:6px;width:7px;height:7px;border-radius:2px;background:{accent}}}
.chips{{margin-top:auto;display:flex;flex-wrap:wrap;gap:7px}}
.chips span{{font:12px ui-monospace,SFMono-Regular,Menlo,monospace;color:{sub};border:1px solid {line};background:{panel2};border-radius:99px;padding:5px 10px}}
.r{{position:relative;flex:1;padding:34px 34px 30px 8px;display:flex;flex-direction:column}}
.win{{flex:1;border-radius:12px;overflow:hidden;border:1px solid {line};background:{panel};box-shadow:0 30px 60px -20px #000c,0 0 0 1px {accent}22}}
.bar{{height:30px;display:flex;align-items:center;gap:7px;padding:0 12px;border-bottom:1px solid {line};background:{panel2}}}
.bar b{{width:9px;height:9px;border-radius:50%;background:{line}}}
.bar span{{margin-left:10px;flex:1;max-width:260px;height:18px;border-radius:6px;background:{bg0};border:1px solid {line};font:11px ui-monospace,Menlo,monospace;color:{muted};display:flex;align-items:center;padding:0 9px}}
.shot{{height:calc(100% - 30px);background:url("{shot}") top left/cover no-repeat}}
.cap{{margin-top:10px;font:11.5px ui-monospace,SFMono-Regular,Menlo,monospace;color:{muted}}}
</style></head><body><div class="card"><div class="grid"></div>
<div class="l"><div class="pill"><i></i>{status}</div><h1>{name}</h1><div class="tag">{tag}</div>
<ul>{facts}</ul><div class="chips">{chips}</div></div>
<div class="r"><div class="win"><div class="bar"><b></b><b></b><b></b><span>{url}</span></div><div class="shot"></div></div>
<div class="cap">{caption}</div></div></div></body></html>"""


def chrome() -> str:
    cands = [os.environ.get("CHROME", ""), shutil.which("chromium") or "", shutil.which("google-chrome") or "",
             str(Path.home() / "Library/Caches/ms-playwright/chromium-1208/chrome-mac-arm64/"
                 "Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing")]
    for c in cands:
        if c and Path(c).exists():
            return c
    sys.exit("Chromium not found; set CHROME=/path/to/chrome")


def main() -> None:
    exe = chrome()
    with tempfile.TemporaryDirectory() as tmp:
        for card in CARDS:
            html = TEMPLATE.format(
                **DARK, accent=card["accent"], name=card["name"], status=card["status"], tag=card["tag"],
                url=card["url"], caption=card["caption"], shot=(SRC / card["shot"]).as_uri(),
                facts="".join(f"<li>{f}</li>" for f in card["facts"]),
                chips="".join(f"<span>{c}</span>" for c in card["chips"]),
            )
            page = Path(tmp) / f"{card['slug']}.html"
            page.write_text(html, encoding="utf-8")
            # headless viewports are shorter than --window-size; render tall, then crop to 1000x500 @2x
            png = Path(tmp) / f"{card['slug']}.png"
            subprocess.run([exe, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                            "--window-size=1000,700", "--force-device-scale-factor=2", "--virtual-time-budget=2000",
                            f"--screenshot={png}", page.as_uri()], check=True, capture_output=True)
            out = OUT / f"{card['slug']}-card.jpg"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(png), "-vf", "crop=2000:1000:0:0", "-q:v", "3", str(out)], check=True)
            print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
