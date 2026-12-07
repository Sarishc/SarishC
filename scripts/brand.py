"""Design tokens and SVG helpers shared by every generated profile asset.

See docs/design-system.md for the rationale behind each token.
"""
from __future__ import annotations

from html import escape

SANS = "-apple-system,BlinkMacSystemFont,&quot;Segoe UI&quot;,Inter,Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"

# Panels are self-contained: "dark" assets carry their own background, so they
# read as intentional product surfaces in both GitHub themes. The hero ships a
# light and a dark variant selected with <picture media="(prefers-color-scheme)">.
DARK = {
    "bg0": "#090B11",       # deep charcoal
    "bg1": "#0E1322",       # midnight navy
    "panel": "#111726",
    "panel2": "#0C1120",
    "line": "#222B3D",
    "grid": "#161D2C",
    "text": "#F4F6FA",      # soft white
    "sub": "#C2CAD6",
    "muted": "#8A94A6",     # slate
    "indigo": "#818CF8",    # electric indigo
    "indigo2": "#6366F1",
    "cyan": "#22D3EE",
    "emerald": "#34D399",
    "amber": "#FBBF24",
}
LIGHT = {
    "bg0": "#FFFFFF",
    "bg1": "#F6F7FB",
    "panel": "#FFFFFF",
    "panel2": "#F3F4F8",
    "line": "#E3E6EE",
    "grid": "#EEF0F5",
    "text": "#0B0F19",
    "sub": "#334155",
    "muted": "#5B6474",
    "indigo": "#4F46E5",
    "indigo2": "#4338CA",
    "cyan": "#0E7490",
    "emerald": "#047857",
    "amber": "#B45309",
}

# One accent per project, used consistently across product, capability and
# lifecycle graphics.
PROJECT = {
    "Heliox AI": "#22D3EE",
    "AgentReady": "#A78BFA",
    "DarwinUX": "#34D399",
    "Engram": "#60A5FA",
    "Versionwell": "#FBBF24",
    "NOVA": "#F472B6",
    "ContextOS": "#94A3B8",
}

REDUCED_MOTION = "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"


def esc(s: str) -> str:
    return escape(s, quote=True)


def text_w(s: str, size: float, mono: bool = False) -> float:
    """Approximate rendered width; good enough for laying out pills and chips."""
    return len(s) * size * (0.61 if mono else 0.56)


def svg_open(w: int, h: int, title: str, desc: str = "", extra_css: str = "") -> str:
    d = f"<desc>{esc(desc)}</desc>" if desc else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
        f'role="img" aria-labelledby="t">\n<title id="t">{esc(title)}</title>{d}\n'
        f"<style>{extra_css}{REDUCED_MOTION}</style>\n"
    )


def panel_bg(w: int, h: int, c: dict, r: int = 16, grid: bool = True) -> str:
    if grid:
        g = (
            f'<defs><pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse">'
            f'<path d="M24 0H0V24" fill="none" stroke="{c["grid"]}" stroke-width="1"/></pattern>'
            f'<linearGradient id="bgg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c["bg0"]}"/>'
            f'<stop offset="1" stop-color="{c["bg1"]}"/></linearGradient></defs>'
            f'<rect width="{w}" height="{h}" rx="{r}" fill="url(#bgg)"/>'
            f'<rect width="{w}" height="{h}" rx="{r}" fill="url(#grid)" opacity="0.6"/>'
        )
    else:
        g = f'<rect width="{w}" height="{h}" rx="{r}" fill="{c["bg0"]}"/>'
    return g + f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="{r - 0.5}" fill="none" stroke="{c["line"]}"/>'


def chip(x: float, y: float, label: str, c: dict, size: float = 13, dot: str | None = None, h: float = 28) -> tuple[str, float]:
    pad = 12
    dw = 14 if dot else 0
    w = pad * 2 + dw + text_w(label, size, mono=True)
    out = f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" rx="{h / 2}" fill="{c["panel2"]}" stroke="{c["line"]}"/>'
    if dot:
        out += f'<circle cx="{x + pad + 3:.1f}" cy="{y + h / 2:.1f}" r="3.5" fill="{dot}"/>'
    out += (
        f'<text x="{x + pad + dw:.1f}" y="{y + h / 2 + size * 0.36:.1f}" font-family="{MONO}" '
        f'font-size="{size}" fill="{c["sub"]}">{esc(label)}</text>'
    )
    return out, w
