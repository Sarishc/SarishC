# Design system

Code lives in `scripts/brand.py`; this page explains the choices. The reasoning behind the overall direction is in [design-decision.md](design-decision.md) and [benchmark-research.md](benchmark-research.md).

## Principles

1. **One idea per block.** Each section has one graphic and at most two lines of prose, like Linear or Vercel product pages.
2. **Proof over adjectives.** Every number is reproducible and every capability is tagged with the project that implements it.
3. **Restraint.** Neutral surfaces, one accent family (indigo → cyan), emerald reserved for live or verified status, and slow, optional motion.
4. **GitHub-native.** No JavaScript, no external CSS, no hot-linked third-party cards. Everything is a committed SVG/JPEG, Markdown, `<picture>`, `<details>` or Mermaid.

## Colour

Every graphic ships a **light and a dark variant**, plus a stacked **mobile** layout where the desktop one would be unreadable on a phone. They are served with `<picture>` media queries on `prefers-color-scheme` and `max-width: 1011px` (see [maintenance.md](maintenance.md#responsive-and-theme-variants)). The one exception is terminal output inside a card, which stays dark in both themes, the way a real terminal does.

| Token | Dark | Light | Use |
| --- | --- | --- | --- |
| `bg0` | `#090B11` deep charcoal | `#FFFFFF` | panel base |
| `bg1` | `#0E1322` midnight navy | `#F6F7FB` | gradient end |
| `text` | `#F4F6FA` soft white | `#0B0F19` | headings |
| `sub` | `#C2CAD6` | `#334155` | body |
| `muted` | `#8A94A6` slate | `#5B6474` | labels, captions |
| `line` | `#222B3D` | `#E3E6EE` | borders |
| `indigo` | `#818CF8` electric indigo | `#4F46E5` | primary accent, AI steps |
| `cyan` | `#22D3EE` | `#0E7490` | data flow, gradient end |
| `emerald` | `#34D399` | `#047857` | **only** live/verified status and human gates |
| `amber` | `#FBBF24` | `#B45309` | decision gates, in-development |

Each project has one fixed accent, used on its product card, capability tags and lifecycle examples: Heliox `#22D3EE` · AgentReady `#A78BFA` · DarwinUX `#34D399` · Engram `#60A5FA` · Versionwell `#FBBF24` · NOVA `#F472B6` · ContextOS `#94A3B8`.

Contrast against the panel (computed, worst case across `bg0`/`bg1`): body `sub` is 11.2:1 dark and 9.7:1 light. Muted captions are 6.1:1 and 5.6:1. Accent text is at least 6.1:1 dark and 4.7:1 light. Every text token passes WCAG AA (4.5:1).

## Type

- **Sans** (system stack: `-apple-system`, Segoe UI, Inter, Helvetica): headings at 700 weight with negative tracking; body at 14–18 px.
- **Mono** (`ui-monospace`, SF Mono, Menlo): eyebrows (uppercase, tracked +1.5), chips, metadata and dates.
- Scale: 50 (hero) · 36–40 (card titles) · 20 (panel titles) · 15–17 (body) · 11–13 (labels).

## Components

| Component | Where | Notes |
| --- | --- | --- |
| Panel | every SVG | 16–18 px radius, 1 px border, charcoal→navy gradient, 24 px grid at 60% opacity |
| Chip | product cards | mono 12 px, pill, `panel2` fill |
| Status pill | product cards | mono uppercase; emerald = live, project accent = open source, amber = in development |
| Text nav | under the hero | plain Markdown anchors: readable, accessible and tiny on mobile |
| Proof row | under the nav | three-cell HTML table of verified numbers, each with its source; text, not an image |
| Capability table | AI engineering | capability · evidence link · verification status, inside `<details>` |
| Browser frame | product cards | real screenshot or verbatim terminal output; the URL bar names the real source and the caption says where the capture came from |

## Motion

- Only SVG CSS animations and SMIL `animateMotion`: dashed data-flow lines, travelling packets, and a soft status pulse.
- 2.4–12 s loops, linear or ease-in-out, never flashing.
- **The first frame is the complete design.** Nothing starts hidden, so the static fallback (reduced motion, camo cache, email clients) loses nothing.
- Every SVG includes `@media (prefers-reduced-motion: reduce){*{animation:none!important}}`.

## Layout

- Desktop graphics are authored at 1000–1200 px and mobile graphics at 600 px, both placed at `width="100%"`. Mobile type is 15–21 px at 600 px, so it renders at roughly 8–11 px in a 293 px phone column. Every fact is also in Markdown, so the image is never the only way to read it.
- Two-column layouts are avoided; GitHub stacks them unpredictably on mobile.
- Depth goes in `<details>`. Above the fold: identity, nav, contact, numbers and the first product.
