#!/usr/bin/env python3
"""Generate the static SVG assets used by the profile README.

Run from the repository root:  python3 scripts/build_assets.py
Edit PRODUCTS / STEPS below, re-run, and commit the regenerated SVGs.
No third-party dependencies; output is deterministic.
"""
from __future__ import annotations

from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"

SANS = "-apple-system,BlinkMacSystemFont,&quot;Segoe UI&quot;,Inter,Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"

PRODUCTS = [
    {
        "slug": "heliox",
        "name": "Heliox AI",
        "tagline": "GPU cost intelligence for ML teams",
        "status": "LIVE · OPEN SOURCE",
        "accent": "#22D3EE",
        "layers": ["Kubernetes GPU agent (NVML)", "Cost attribution + forecasting", "AWS · GCP · Azure billing"],
        "chips": ["FastAPI", "PostgreSQL", "Redis", "Next.js", "Kubernetes", "Terraform"],
    },
    {
        "slug": "agentready",
        "name": "AgentReady",
        "tagline": "How AI assistants see, cite, and rank your brand",
        "status": "LIVE · PRIVATE REPO",
        "accent": "#A78BFA",
        "layers": ["Multi-engine scan orchestration", "Visibility scoring + action plans", "Auth · billing · multi-tenant"],
        "chips": ["Next.js", "tRPC", "Prisma", "Clerk", "Stripe", "OpenAI · Anthropic"],
    },
    {
        "slug": "darwinux",
        "name": "DarwinUX",
        "tagline": "Software that learns how to redesign itself",
        "status": "OPEN SOURCE · RESEARCH",
        "accent": "#34D399",
        "layers": ["Telemetry → behavioral signals", "LangGraph research + decision", "Sandbox · experiment · human gate"],
        "chips": ["LangGraph", "FastAPI", "pgvector", "Next.js", "Zod", "OpenTelemetry"],
    },
    {
        "slug": "engram",
        "name": "Engram",
        "tagline": "A provider-agnostic memory layer for LLM apps",
        "status": "OPEN SOURCE",
        "accent": "#60A5FA",
        "layers": ["Multimodal ingestion", "Hybrid retrieval + knowledge graph", "OpenAI · Anthropic · Gemini · local"],
        "chips": ["FastAPI", "PostgreSQL", "Chroma · Pinecone", "Redis/RQ", "Whisper", "Next.js"],
    },
    {
        "slug": "versionwell",
        "name": "Versionwell",
        "tagline": "Evidence-backed migrations when APIs and SDKs change",
        "status": "IN DEVELOPMENT · PRIVATE",
        "accent": "#F59E0B",
        "layers": ["OpenAPI diff + breaking changes", "Repository usage impact analysis", "Sandboxed patch validation"],
        "chips": ["Next.js", "Supabase", "GitHub App", "OpenAPI", "OpenAI"],
    },
]

STEPS = [
    ("01", "Idea", "problem framing"),
    ("02", "Strategy", "scope · users · MVP"),
    ("03", "System design", "data model · APIs"),
    ("04", "Engineering", "frontend · backend"),
    ("05", "AI integration", "agents · RAG · evals"),
    ("06", "Testing", "unit · integration · CI"),
    ("07", "Deployment", "IaC · containers · cloud"),
    ("08", "Iteration", "telemetry · feedback"),
]


def chip_row(chips: list[str], x: float, y: float) -> str:
    out, cx = [], x
    for c in chips:
        w = 16 + len(c) * 7.4
        out.append(
            f'<rect x="{cx:.1f}" y="{y}" width="{w:.1f}" height="26" rx="13" fill="#111827" stroke="#273449"/>'
            f'<text x="{cx + w / 2:.1f}" y="{y + 17.5}" text-anchor="middle" font-family="{MONO}" font-size="12" fill="#CBD5E1">{escape(c)}</text>'
        )
        cx += w + 8
    return "".join(out)


def product_card(p: dict) -> str:
    a = p["accent"]
    layers = "".join(
        f'<g transform="translate(0 {i * 46})">'
        f'<rect width="300" height="36" rx="8" fill="#0F172A" stroke="{a}" stroke-opacity="{0.85 - i * 0.25:.2f}"/>'
        f'<circle cx="18" cy="18" r="4" fill="{a}" class="pulse d{i}"/>'
        f'<text x="32" y="23" font-family="{SANS}" font-size="13" fill="#E2E8F0">{escape(l)}</text></g>'
        for i, l in enumerate(p["layers"])
    )
    sw = 14 + len(p["status"]) * 7.6
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="230" viewBox="0 0 1000 230" role="img" aria-label="{escape(p['name'])}: {escape(p['tagline'])}">
  <title>{escape(p['name'])} — {escape(p['tagline'])}</title>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0B0F17"/><stop offset="1" stop-color="#0E1424"/></linearGradient>
    <radialGradient id="g" cx="0.85" cy="0.45" r="0.5"><stop offset="0" stop-color="{a}" stop-opacity="0.13"/><stop offset="1" stop-color="{a}" stop-opacity="0"/></radialGradient>
    <style>.pulse{{animation:p 3s ease-in-out infinite}}.d1{{animation-delay:1s}}.d2{{animation-delay:2s}}
    .flow{{stroke-dasharray:3 7;animation:f 2s linear infinite}}
    @keyframes p{{0%,100%{{opacity:.35}}50%{{opacity:1}}}}@keyframes f{{to{{stroke-dashoffset:-20}}}}
    @media (prefers-reduced-motion: reduce){{.pulse,.flow{{animation:none}}}}</style>
  </defs>
  <rect width="1000" height="230" rx="16" fill="url(#bg)"/>
  <rect width="1000" height="230" rx="16" fill="url(#g)"/>
  <rect x="0.5" y="0.5" width="999" height="229" rx="15.5" fill="none" stroke="#1F2937"/>
  <rect x="0" y="34" width="4" height="64" rx="2" fill="{a}"/>
  <rect x="36" y="32" width="{sw:.1f}" height="22" rx="11" fill="none" stroke="{a}" stroke-opacity="0.6"/>
  <text x="{36 + sw / 2:.1f}" y="47.5" text-anchor="middle" font-family="{MONO}" font-size="11" letter-spacing="0.6" fill="{a}">{escape(p['status'])}</text>
  <text x="34" y="104" font-family="{SANS}" font-size="40" font-weight="700" letter-spacing="-0.8" fill="#F8FAFC">{escape(p['name'])}</text>
  <text x="36" y="138" font-family="{SANS}" font-size="18" fill="#94A3B8">{escape(p['tagline'])}</text>
  {chip_row(p['chips'], 36, 170)}
  <g transform="translate(660 44)">
    <path class="flow" d="M150 36 V46 M150 82 V92" stroke="{a}" stroke-width="1.5" fill="none"/>
    {layers}
  </g>
</svg>
"""


def lifecycle() -> str:
    W, H = 1200, 400
    cols, gap, top = 4, 24, 70
    cw = (W - 80 - gap * (cols - 1)) / cols
    ch = 118
    cells = []
    for i, (n, title, sub) in enumerate(STEPS):
        r, c = divmod(i, cols)
        x = 40 + c * (cw + gap)
        y = top + r * (ch + 56)
        ai = title == "AI integration"
        stroke = "#22D3EE" if ai else "#273449"
        cells.append(
            f'<g transform="translate({x:.1f} {y})">'
            f'<rect width="{cw:.1f}" height="{ch}" rx="12" fill="{"#0F1A2E" if ai else "#0F172A"}" stroke="{stroke}"/>'
            f'<text x="20" y="34" font-family="{MONO}" font-size="13" fill="#64748B">{n}</text>'
            f'<circle cx="{cw - 22:.1f}" cy="29" r="4.5" fill="#22D3EE" class="pulse" style="animation-delay:{i * 0.4:.1f}s"/>'
            f'<text x="20" y="72" font-family="{SANS}" font-size="22" font-weight="650" fill="#F1F5F9">{escape(title)}</text>'
            f'<text x="20" y="98" font-family="{MONO}" font-size="13" fill="#94A3B8">{escape(sub)}</text></g>'
        )
    y1 = top + ch / 2
    y2 = top + ch + 56 + ch / 2
    paths = []
    for c in range(cols - 1):
        x0 = 40 + c * (cw + gap) + cw
        paths.append(f"M{x0:.1f} {y1} h{gap}")
        paths.append(f"M{x0:.1f} {y2} h{gap}")
    xr = 40 + (cols - 1) * (cw + gap) + cw / 2
    xl = 40 + cw / 2
    paths.append(f"M{xr:.1f} {top + ch} v28 H{xl:.1f} v28")
    d = " ".join(paths)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Zero-to-one product lifecycle: idea, strategy, system design, engineering, AI integration, testing, deployment, iteration">
  <title>Zero-to-one product engineering lifecycle</title>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0B0F17"/><stop offset="1" stop-color="#0E1424"/></linearGradient>
    <linearGradient id="a" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#22D3EE"/><stop offset="1" stop-color="#A78BFA"/></linearGradient>
    <style>.pulse{{animation:p 3.2s ease-in-out infinite}}.flow{{stroke-dasharray:4 8;animation:f 2.2s linear infinite}}
    @keyframes p{{0%,100%{{opacity:.25}}50%{{opacity:1}}}}@keyframes f{{to{{stroke-dashoffset:-24}}}}
    @media (prefers-reduced-motion: reduce){{.pulse,.flow{{animation:none}}}}</style>
  </defs>
  <rect width="{W}" height="{H}" rx="16" fill="url(#bg)"/>
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="15.5" fill="none" stroke="#1F2937"/>
  <text x="40" y="44" font-family="{MONO}" font-size="14" fill="#7DD3FC">zero-to-one · one owner across the whole lifecycle</text>
  <path class="flow" d="{d}" fill="none" stroke="url(#a)" stroke-width="2"/>
  {''.join(cells)}
</svg>
"""


def main() -> None:
    (OUT / "products").mkdir(parents=True, exist_ok=True)
    for p in PRODUCTS:
        (OUT / "products" / f"{p['slug']}.svg").write_text(product_card(p), encoding="utf-8")
    (OUT / "lifecycle.svg").write_text(lifecycle(), encoding="utf-8")
    print(f"wrote {len(PRODUCTS)} product cards and lifecycle.svg")


if __name__ == "__main__":
    main()
