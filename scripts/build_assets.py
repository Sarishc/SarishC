#!/usr/bin/env python3
"""Generate every static SVG used by the profile README.

    python3 scripts/build_assets.py

Pure standard library, deterministic output. Content lives in the data blocks
below; tokens live in brand.py. Animated assets keep their first frame fully
readable, so they degrade to a static image where animation is unsupported or
prefers-reduced-motion is set.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from brand import DARK, LIGHT, MONO, PROJECT, SANS, chip, esc, panel_bg, svg_open, text_w  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / "assets"

# --------------------------------------------------------------------------- data

NAV = [
    ("products", "Products"),
    ("ai", "AI Engineering"),
    ("architecture", "Architecture"),
    ("stack", "Stack"),
    ("activity", "Activity"),
    ("portfolio", "Portfolio ↗"),
    ("connect", "Let's connect →"),
]

# Every number here is reproducible; method in docs/profile-audit.md#verified-numbers
SNAPSHOT = [
    ("2", "live products", "Heliox AI · AgentReady"),
    ("5", "flagship builds", "idea → architecture → code"),
    ("1,400+", "automated tests", "Heliox · DarwinUX · Engram"),
    ("0→1", "ownership", "product · infra · AI · UX"),
]

SECONDARY = [
    {
        "slug": "darwinux", "name": "DarwinUX", "status": "OPEN SOURCE · RESEARCH",
        "tag": "Software that learns how to redesign itself",
        "chips": ["LangGraph", "FastAPI", "pgvector", "Next.js", "OpenTelemetry"],
        "layers": ["telemetry → signals", "LangGraph research → gate", "sandbox → human approval"],
    },
    {
        "slug": "engram", "name": "Engram", "status": "OPEN SOURCE",
        "tag": "A provider-agnostic memory layer for LLM apps",
        "chips": ["FastAPI", "PostgreSQL", "Chroma · Pinecone", "Redis/RQ", "Whisper"],
        "layers": ["multimodal ingestion", "hybrid retrieval + graph", "OpenAI · Anthropic · Gemini"],
    },
    {
        "slug": "versionwell", "name": "Versionwell", "status": "IN DEVELOPMENT · PRIVATE",
        "tag": "Evidence-backed migrations when APIs change",
        "chips": ["Next.js", "Supabase", "GitHub App", "OpenAPI", "OpenAI"],
        "layers": ["OpenAPI diff → breaking changes", "repo usage impact plan", "sandboxed patch validation"],
    },
]
SECONDARY_ACCENT = {"darwinux": PROJECT["DarwinUX"], "engram": PROJECT["Engram"], "versionwell": PROJECT["Versionwell"]}

CAPABILITIES = [
    ("AI applications", "products people pay for, not demos", [
        ("Multi-provider LLMs", ["AgentReady", "Engram"]),
        ("Structured outputs", ["DarwinUX"]),
        ("AI-native SaaS", ["AgentReady", "Heliox AI"]),
        ("Multimodal ingestion", ["Engram"]),
        ("Voice AI", ["NOVA"]),
    ]),
    ("Agentic systems", "bounded, stateful, human-gated", [
        ("LangGraph orchestration", ["DarwinUX"]),
        ("Human-in-the-loop gates", ["DarwinUX"]),
        ("Durable run state", ["AgentReady"]),
        ("Stale-run recovery", ["AgentReady"]),
        ("Guardrails by design", ["DarwinUX", "Versionwell"]),
    ]),
    ("Retrieval & memory", "grounding that survives a vendor swap", [
        ("RAG pipelines", ["Engram", "ContextOS"]),
        ("Vector stores", ["Engram", "DarwinUX", "ContextOS"]),
        ("Hybrid search", ["Engram"]),
        ("Embeddings", ["Engram"]),
        ("Knowledge graphs", ["Engram"]),
    ]),
    ("AI reliability", "measured, traced, reversible", [
        ("Golden-set evals", ["DarwinUX"]),
        ("Prompt versioning", ["DarwinUX"]),
        ("Typed provider failures", ["AgentReady"]),
        ("OpenTelemetry tracing", ["DarwinUX", "Heliox AI"]),
        ("Sandboxed validation", ["DarwinUX", "Versionwell"]),
    ]),
]

STACK = [
    ("Languages", ["Python", "TypeScript", "JavaScript", "SQL"]),
    ("AI & ML", ["OpenAI", "Anthropic", "Gemini", "LangGraph", "LangChain", "Whisper"]),
    ("Frontend", ["Next.js", "React", "Tailwind CSS", "tRPC"]),
    ("Backend", ["FastAPI", "Node.js", "SQLAlchemy", "Temporal"]),
    ("Data & storage", ["PostgreSQL", "pgvector", "Redis", "Prisma"]),
    ("Cloud & infra", ["AWS", "Docker", "Kubernetes", "Terraform", "Vercel"]),
    ("Data engineering", ["Kafka", "Spark", "Delta Lake"]),
    ("Quality & observability", ["pytest", "Playwright", "GitHub Actions", "OpenTelemetry"]),
]
STACK_HUE = ["#818CF8", "#A78BFA", "#22D3EE", "#60A5FA", "#34D399", "#FBBF24", "#F472B6", "#94A3B8"]

LIFECYCLE = [
    ("Discover", "Buyers now ask AI assistants", "AgentReady"),
    ("Define", "Idle waste, cost per model", "Heliox AI"),
    ("Architect", "Bounded graph + human gates", "DarwinUX"),
    ("Build", "Next.js · tRPC · Prisma · Stripe", "AgentReady"),
    ("Evaluate", "Golden-set evals per stage", "DarwinUX"),
    ("Deploy", "Terraform → ECS · Helm agent", "Heliox AI"),
    ("Iterate", "Experiment → promote / rollback", "DarwinUX"),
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

# --------------------------------------------------------------------------- hero


def hero(c: dict, theme: str) -> str:
    W, H = 1200, 300
    css = (
        ".flow{stroke-dasharray:3 9;animation:d 2.6s linear infinite}"
        "@keyframes d{to{stroke-dashoffset:-24}}"
        ".blink{animation:b 2.4s ease-in-out infinite}@keyframes b{50%{opacity:.35}}"
    )
    s = svg_open(W, H, "Sarish Chavan — I build AI products from 0 to 1",
                 "Full-Stack AI Engineer, product builder and systems thinker. An agent workflow diagram animates on the right.", css)
    s += panel_bg(W, H, c, r=18)
    s += (
        f'<defs><linearGradient id="acc" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{c["indigo"]}"/>'
        f'<stop offset="1" stop-color="{c["cyan"]}"/></linearGradient>'
        f'<radialGradient id="glow" cx="0.8" cy="0.5" r="0.45"><stop offset="0" stop-color="{c["indigo2"]}" stop-opacity="{0.18 if theme == "dark" else 0.08}"/>'
        f'<stop offset="1" stop-color="{c["indigo2"]}" stop-opacity="0"/></radialGradient></defs>'
        f'<rect width="{W}" height="{H}" rx="18" fill="url(#glow)"/>'
    )
    # identity
    s += (
        f'<text x="56" y="76" font-family="{MONO}" font-size="14" letter-spacing="3.5" fill="{c["muted"]}">SARISH CHAVAN</text>'
        f'<circle cx="232" cy="71" r="4" fill="{c["emerald"]}" class="blink"/>'
        f'<text x="244" y="76" font-family="{MONO}" font-size="12.5" fill="{c["emerald"]}">currently building · Heliox AI</text>'
        f'<text x="54" y="138" font-family="{SANS}" font-size="50" font-weight="700" letter-spacing="-1.4" fill="{c["text"]}">'
        f'I build AI products</text>'
        f'<text x="54" y="194" font-family="{SANS}" font-size="50" font-weight="700" letter-spacing="-1.4" fill="{c["text"]}">'
        f'from <tspan fill="url(#acc)">0 → 1</tspan>.</text>'
        f'<text x="56" y="234" font-family="{SANS}" font-size="18" font-weight="600" fill="{c["sub"]}">'
        f'Full-Stack AI Engineer · Product Builder · Systems Thinker</text>'
        f'<text x="56" y="262" font-family="{SANS}" font-size="15" fill="{c["muted"]}">'
        f'Intelligent, reliable products — from the first idea to production.</text>'
    )
    # agent workflow graph
    nodes = {
        "req": (735, 150, "request"),
        "plan": (850, 150, "planner"),
        "mem": (975, 78, "memory"),
        "llm": (975, 150, "LLMs"),
        "guard": (975, 222, "guardrails"),
        "eval": (1095, 150, "evals"),
    }
    edges = [("req", "plan"), ("plan", "mem"), ("plan", "llm"), ("plan", "guard"), ("mem", "eval"), ("llm", "eval"), ("guard", "eval")]
    paths = []
    for i, (a, b) in enumerate(edges):
        ax, ay, _ = nodes[a]
        bx, by, _ = nodes[b]
        mx = (ax + bx) / 2
        d = f"M{ax + 44} {ay} C{mx} {ay} {mx} {by} {bx - 44} {by}"
        paths.append(d)
        s += f'<path id="e{i}" d="{d}" fill="none" stroke="{c["line"]}" stroke-width="1.5"/>'
        s += f'<path d="{d}" fill="none" stroke="url(#acc)" stroke-width="1.5" class="flow" opacity="0.8"/>'
    for i, d in enumerate(paths):
        s += (
            f'<circle r="3.2" fill="{c["cyan"]}"><animateMotion dur="2.8s" begin="{(i * 0.37) % 2.8:.2f}s" '
            f'repeatCount="indefinite" path="{d}"/></circle>'
        )
    for key, (x, y, label) in nodes.items():
        hot = key in ("llm", "eval")
        s += (
            f'<rect x="{x - 44}" y="{y - 17}" width="88" height="34" rx="9" fill="{c["panel"]}" '
            f'stroke="{c["indigo"] if hot else c["line"]}" stroke-opacity="{0.9 if hot else 1}"/>'
            f'<text x="{x}" y="{y + 4.5}" text-anchor="middle" font-family="{MONO}" font-size="12.5" fill="{c["sub"]}">{label}</text>'
        )
    s += f'<text x="735" y="276" font-family="{MONO}" font-size="11.5" fill="{c["muted"]}">agent workflow · bounded · evaluated · observable</text>'
    return s + "</svg>\n"


# --------------------------------------------------------------------------- nav


def nav_pill(label: str, primary: bool) -> str:
    c = DARK
    size = 14
    w = int(text_w(label, size) + 40)
    h = 38
    fill = c["indigo2"] if primary else c["panel"]
    stroke = c["indigo"] if primary else c["line"]
    tc = "#FFFFFF" if primary else c["text"]
    s = svg_open(w, h, label)
    s += (
        f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="{(h - 1) / 2}" fill="{fill}" stroke="{stroke}"/>'
        f'<text x="{w / 2}" y="{h / 2 + 5}" text-anchor="middle" font-family="{SANS}" font-size="{size}" '
        f'font-weight="600" fill="{tc}">{esc(label)}</text>'
    )
    return s + "</svg>\n"


# --------------------------------------------------------------------------- snapshot


def snapshot() -> str:
    c = DARK
    W, H = 1000, 150
    s = svg_open(W, H, "Engineering snapshot: " + "; ".join(f"{n} {l}" for n, l, _ in SNAPSHOT))
    gap = 14
    cw = (W - gap * 3) / 4
    for i, (num, label, sub) in enumerate(SNAPSHOT):
        x = i * (cw + gap)
        s += (
            f'<g transform="translate({x:.1f} 0)">'
            f'<rect x="0.5" y="0.5" width="{cw - 1:.1f}" height="{H - 1}" rx="14" fill="{c["bg0"]}" stroke="{c["line"]}"/>'
            f'<rect x="18" y="20" width="22" height="3" rx="1.5" fill="{[c["emerald"], c["indigo"], c["cyan"], c["amber"]][i]}"/>'
            f'<text x="18" y="76" font-family="{SANS}" font-size="40" font-weight="700" letter-spacing="-1" fill="{c["text"]}">{esc(num)}</text>'
            f'<text x="18" y="104" font-family="{SANS}" font-size="16" font-weight="600" fill="{c["sub"]}">{esc(label)}</text>'
            f'<text x="18" y="128" font-family="{MONO}" font-size="12" fill="{c["muted"]}">{esc(sub)}</text></g>'
        )
    return s + "</svg>\n"


# --------------------------------------------------------------------------- secondary product cards


def secondary(p: dict) -> str:
    c = DARK
    a = SECONDARY_ACCENT[p["slug"]]
    W, H = 1000, 220
    css = ".p{animation:p 3s ease-in-out infinite}.d1{animation-delay:1s}.d2{animation-delay:2s}@keyframes p{50%{opacity:.35}}"
    s = svg_open(W, H, f'{p["name"]} — {p["tag"]}', "Architecture illustration, not a screenshot.", css)
    s += panel_bg(W, H, c, r=16)
    sw = text_w(p["status"], 11, True) + len(p["status"]) * 0.6 + 26
    s += (
        f'<rect x="0" y="30" width="4" height="56" rx="2" fill="{a}"/>'
        f'<rect x="32" y="28" width="{sw:.1f}" height="22" rx="11" fill="none" stroke="{a}" stroke-opacity="0.6"/>'
        f'<text x="{32 + 13}" y="43.5" font-family="{MONO}" font-size="11" letter-spacing="0.6" fill="{a}">{esc(p["status"])}</text>'
        f'<text x="30" y="98" font-family="{SANS}" font-size="36" font-weight="700" letter-spacing="-0.8" fill="{c["text"]}">{esc(p["name"])}</text>'
        f'<text x="32" y="130" font-family="{SANS}" font-size="17" fill="{c["muted"]}">{esc(p["tag"])}</text>'
    )
    x = 32
    for ch in p["chips"]:
        out, w = chip(x, 158, ch, c, size=12, h=26)
        s += out
        x += w + 8
    s += f'<g transform="translate(650 30)"><text x="0" y="0" font-family="{MONO}" font-size="10.5" letter-spacing="1.2" fill="{c["muted"]}">ARCHITECTURE ILLUSTRATION</text>'
    for i, layer in enumerate(p["layers"]):
        y = 16 + i * 52
        s += (
            f'<rect x="0" y="{y}" width="318" height="38" rx="9" fill="{c["panel"]}" stroke="{a}" stroke-opacity="{0.85 - i * 0.22:.2f}"/>'
            f'<circle cx="18" cy="{y + 19}" r="4" fill="{a}" class="p d{i}"/>'
            f'<text x="32" y="{y + 24}" font-family="{MONO}" font-size="12.5" fill="{c["sub"]}">{esc(layer)}</text>'
        )
        if i < len(p["layers"]) - 1:
            s += f'<path d="M159 {y + 38} V{y + 52}" stroke="{a}" stroke-opacity="0.6" stroke-width="1.5"/>'
    return s + "</g></svg>\n"


# --------------------------------------------------------------------------- capability map


def capabilities() -> str:
    c = DARK
    W, H = 1000, 596
    s = svg_open(W, H, "AI engineering capability map",
                 "Four domains — AI applications, agentic systems, retrieval and memory, AI reliability — each capability tagged with the projects that implement it.")
    s += panel_bg(W, H, c, r=18)
    pw, ph = 462, 252
    for i, (title, sub, caps) in enumerate(CAPABILITIES):
        col, row = i % 2, i // 2
        x0, y0 = 28 + col * (pw + 20), 28 + row * (ph + 20)
        s += (
            f'<g transform="translate({x0} {y0})">'
            f'<rect x="0.5" y="0.5" width="{pw - 1}" height="{ph - 1}" rx="14" fill="{c["panel2"]}" stroke="{c["line"]}"/>'
            f'<text x="22" y="38" font-family="{SANS}" font-size="20" font-weight="700" fill="{c["text"]}">{esc(title)}</text>'
            f'<text x="22" y="60" font-family="{MONO}" font-size="12" fill="{c["muted"]}">{esc(sub)}</text>'
        )
        for j, (cap, projs) in enumerate(caps):
            y = 82 + j * 33
            s += f'<text x="22" y="{y + 15}" font-family="{SANS}" font-size="15" fill="{c["sub"]}">{esc(cap)}</text>'
            px = pw - 22
            for proj in reversed(projs):
                label = proj.split()[0]
                w = text_w(label, 11, True) + 22
                px -= w
                col_ = PROJECT[proj]
                s += (
                    f'<rect x="{px:.1f}" y="{y}" width="{w:.1f}" height="21" rx="10.5" fill="none" stroke="{col_}" stroke-opacity="0.55"/>'
                    f'<circle cx="{px + 9:.1f}" cy="{y + 10.5}" r="3" fill="{col_}"/>'
                    f'<text x="{px + 16:.1f}" y="{y + 14.5}" font-family="{MONO}" font-size="11" fill="{col_}">{esc(label)}</text>'
                )
                px -= 6
        s += "</g>"
    s += f'<text x="30" y="{H - 14}" font-family="{MONO}" font-size="11.5" fill="{c["muted"]}">every tag maps to code — evidence links below the map</text>'
    return s + "</svg>\n"


# --------------------------------------------------------------------------- stack


def stack() -> str:
    c = DARK
    W = 1000
    rowh = 46
    H = 36 + len(STACK) * rowh + 16
    s = svg_open(W, H, "Technology stack", "; ".join(f"{k}: {', '.join(v)}" for k, v in STACK))
    s += panel_bg(W, H, c, r=18, grid=False)
    for i, (cat, items) in enumerate(STACK):
        y = 30 + i * rowh
        hue = STACK_HUE[i]
        s += (
            f'<rect x="28" y="{y + 9}" width="4" height="16" rx="2" fill="{hue}"/>'
            f'<text x="42" y="{y + 22}" font-family="{SANS}" font-size="14" font-weight="600" fill="{c["sub"]}">{esc(cat)}</text>'
        )
        x = 250
        for it in items:
            mono2 = "".join(w[0] for w in it.replace(".", " ").replace("-", " ").split())[:2].upper() or it[:2].upper()
            w = text_w(it, 13) + 52
            s += (
                f'<rect x="{x}" y="{y + 2}" width="{w:.1f}" height="30" rx="8" fill="{c["panel2"]}" stroke="{c["line"]}"/>'
                f'<rect x="{x + 6}" y="{y + 8}" width="18" height="18" rx="5" fill="{hue}" fill-opacity="0.16" stroke="{hue}" stroke-opacity="0.5"/>'
                f'<text x="{x + 15}" y="{y + 21}" text-anchor="middle" font-family="{MONO}" font-size="8.5" font-weight="700" fill="{hue}">{esc(mono2)}</text>'
                f'<text x="{x + 32}" y="{y + 22}" font-family="{SANS}" font-size="13" fill="{c["text"]}">{esc(it)}</text>'
            )
            x += w + 8
        if i < len(STACK) - 1:
            s += f'<path d="M28 {y + rowh - 4} H{W - 28}" stroke="{c["grid"]}"/>'
    return s + "</svg>\n"


# --------------------------------------------------------------------------- lifecycle


def lifecycle() -> str:
    c = DARK
    W, H = 1000, 330
    css = ".flow{stroke-dasharray:4 8;animation:f 2.4s linear infinite}@keyframes f{to{stroke-dashoffset:-24}}"
    s = svg_open(W, H, "Zero-to-one lifecycle: " + " → ".join(t for t, _, _ in LIFECYCLE),
                 "Each step is paired with a real example from a shipped project.", css)
    s += panel_bg(W, H, c, r=18)
    s += (
        f'<defs><linearGradient id="acc" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{c["indigo"]}"/>'
        f'<stop offset="1" stop-color="{c["cyan"]}"/></linearGradient></defs>'
    )
    n = len(LIFECYCLE)
    left, right = 34, W - 34
    step = (right - left) / n
    cy = 112
    s += f'<path d="M{left + step / 2} {cy} H{right - step / 2}" stroke="{c["line"]}" stroke-width="2"/>'
    s += f'<path class="flow" d="M{left + step / 2} {cy} H{right - step / 2}" stroke="url(#acc)" stroke-width="2"/>'
    s += (
        f'<path class="flow" d="M{right - step / 2} {cy + 126} V{H - 34} H{left + step / 2} V{cy + 126}" fill="none" '
        f'stroke="{c["line"]}" stroke-width="1.5"/>'
        f'<text x="{W / 2}" y="{H - 40}" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{c["muted"]}">'
        f'feedback from production starts the next loop</text>'
    )
    s += f'<text x="34" y="46" font-family="{MONO}" font-size="12.5" letter-spacing="1.5" fill="{c["muted"]}">ONE OWNER · IDEA TO PRODUCTION</text>'
    for i, (title, ex, proj) in enumerate(LIFECYCLE):
        x = left + step * i + step / 2
        col = PROJECT[proj]
        s += (
            f'<circle cx="{x:.1f}" cy="{cy}" r="16" fill="{c["bg0"]}" stroke="{c["indigo"]}" stroke-width="1.5"/>'
            f'<text x="{x:.1f}" y="{cy + 4.5}" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{c["sub"]}">{i + 1:02d}</text>'
            f'<text x="{x:.1f}" y="{cy + 48}" text-anchor="middle" font-family="{SANS}" font-size="17" font-weight="700" fill="{c["text"]}">{esc(title)}</text>'
        )
        # wrap example into two lines
        words = ex.split()
        l1, l2 = [], []
        for w in words:
            (l1 if len(" ".join(l1 + [w])) <= 17 and not l2 else l2).append(w)
        s += f'<text x="{x:.1f}" y="{cy + 72}" text-anchor="middle" font-family="{SANS}" font-size="12.5" fill="{c["muted"]}">{esc(" ".join(l1))}</text>'
        if l2:
            s += f'<text x="{x:.1f}" y="{cy + 89}" text-anchor="middle" font-family="{SANS}" font-size="12.5" fill="{c["muted"]}">{esc(" ".join(l2))}</text>'
        s += (
            f'<circle cx="{x - text_w(proj, 11, True) / 2 - 6:.1f}" cy="{cy + 110}" r="3" fill="{col}"/>'
            f'<text x="{x + 4:.1f}" y="{cy + 114}" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{col}">{esc(proj)}</text>'
        )
    return s + "</svg>\n"


# --------------------------------------------------------------------------- DarwinUX animated architecture


def darwin_arch() -> str:
    c = DARK
    W, H = 1000, 420
    css = ".flow{stroke-dasharray:5 9;animation:f 3s linear infinite}@keyframes f{to{stroke-dashoffset:-28}}"
    s = svg_open(W, H, "DarwinUX architecture: evidence-driven, human-gated UI evolution loop",
                 "Telemetry, signals, product memory, LangGraph research graph, decision gate, candidate spec, sandbox evaluation, experiment, human approval, next generation.", css)
    s += panel_bg(W, H, c, r=18)
    s += (
        f'<defs><linearGradient id="acc" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{c["indigo"]}"/>'
        f'<stop offset="1" stop-color="{c["emerald"]}"/></linearGradient></defs>'
        f'<text x="34" y="44" font-family="{MONO}" font-size="12.5" letter-spacing="1.5" fill="{c["muted"]}">DARWINUX · THE EVOLUTION LOOP</text>'
    )
    top, bot = 120, 290
    xs = [110, 300, 500, 700, 890]
    loop = f"M{xs[0]} {top} H{xs[-1]} C{xs[-1] + 70} {top} {xs[-1] + 70} {bot} {xs[-1]} {bot} H{xs[0]} C{xs[0] - 70} {bot} {xs[0] - 70} {top} {xs[0]} {top} Z"
    s += f'<path d="{loop}" fill="none" stroke="{c["line"]}" stroke-width="2"/>'
    s += f'<path class="flow" d="{loop}" fill="none" stroke="url(#acc)" stroke-width="2" opacity="0.9"/>'
    for k in range(3):
        s += f'<circle r="4.5" fill="{c["emerald"]}"><animateMotion dur="12s" begin="{k * 4}s" repeatCount="indefinite" path="{loop}"/></circle>'
    pos = [(x, top) for x in xs] + [(x, bot) for x in reversed(xs)]
    kind_style = {
        "n": (c["line"], c["panel"]),
        "ai": (c["indigo"], c["panel"]),
        "gate": (c["amber"], c["panel"]),
        "human": (c["emerald"], c["panel"]),
    }
    for (x, y), (name, sub, kind) in zip(pos, DARWIN_LOOP):
        stroke, fill = kind_style[kind]
        s += (
            f'<rect x="{x - 82}" y="{y - 30}" width="164" height="60" rx="11" fill="{fill}" stroke="{stroke}" stroke-width="1.4"/>'
            f'<text x="{x}" y="{y - 4}" text-anchor="middle" font-family="{SANS}" font-size="15" font-weight="700" fill="{c["text"]}">{esc(name)}</text>'
            f'<text x="{x}" y="{y + 16}" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{c["muted"]}">{esc(sub)}</text>'
        )
    legend = [(c["indigo"], "AI step"), (c["amber"], "decision gate"), (c["emerald"], "human gate")]
    lx = 34
    for col, lab in legend:
        s += (
            f'<rect x="{lx}" y="{H - 40}" width="14" height="14" rx="4" fill="none" stroke="{col}" stroke-width="1.5"/>'
            f'<text x="{lx + 22}" y="{H - 28}" font-family="{MONO}" font-size="12" fill="{c["muted"]}">{lab}</text>'
        )
        lx += 40 + text_w(lab, 12, True)
    s += (
        f'<text x="{W - 34}" y="{H - 28}" text-anchor="end" font-family="{MONO}" font-size="12" fill="{c["sub"]}">'
        f'AI never edits source · never ships without approval</text>'
    )
    return s + "</svg>\n"


# --------------------------------------------------------------------------- footer CTA


def footer() -> str:
    c = DARK
    W, H = 1000, 200
    css = ".flow{stroke-dasharray:3 9;animation:f 3s linear infinite}@keyframes f{to{stroke-dashoffset:-24}}"
    s = svg_open(W, H, "Have something ambitious to build?",
                 "I work with founders and engineering teams to take AI products from idea to production.", css)
    s += panel_bg(W, H, c, r=18)
    s += (
        f'<defs><linearGradient id="acc" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{c["indigo"]}"/>'
        f'<stop offset="1" stop-color="{c["cyan"]}"/></linearGradient></defs>'
        f'<path class="flow" d="M40 160 H960" stroke="url(#acc)" stroke-width="1.5" opacity="0.7"/>'
        f'<text x="500" y="86" text-anchor="middle" font-family="{SANS}" font-size="34" font-weight="700" letter-spacing="-0.8" fill="{c["text"]}">'
        f'Have something ambitious to build?</text>'
        f'<text x="500" y="122" text-anchor="middle" font-family="{SANS}" font-size="16.5" fill="{c["muted"]}">'
        f'I work with founders and engineering teams to take AI products from idea to production.</text>'
    )
    return s + "</svg>\n"


# --------------------------------------------------------------------------- main


def write(rel: str, content: str) -> None:
    p = A / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")


def main() -> None:
    write("hero/hero-dark.svg", hero(DARK, "dark"))
    write("hero/hero-light.svg", hero(LIGHT, "light"))
    for i, (slug, label) in enumerate(NAV):
        write(f"nav/{slug}.svg", nav_pill(label, primary=slug == "connect"))
    write("snapshot/snapshot.svg", snapshot())
    for p in SECONDARY:
        write(f"products/{p['slug']}.svg", secondary(p))
    write("capabilities/capability-map.svg", capabilities())
    write("skills/stack.svg", stack())
    write("architecture/lifecycle.svg", lifecycle())
    write("architecture/darwinux-loop.svg", darwin_arch())
    write("footer/cta.svg", footer())
    print("assets written")


if __name__ == "__main__":
    main()
