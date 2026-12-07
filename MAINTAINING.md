# Maintaining this profile

| What | How it updates |
| --- | --- |
| `assets/hero.svg` | Hand-edited SVG. Animations are CSS-only and respect `prefers-reduced-motion`. |
| `assets/products/*.svg`, `assets/lifecycle.svg` | Generated: edit `PRODUCTS` / `STEPS` in `scripts/build_assets.py`, run `python3 scripts/build_assets.py`, commit. No dependencies. |
| Contribution snake | `.github/workflows/snake.yml` runs daily and force-pushes two SVGs to the `output` branch. It only reads public contribution data; it never commits to `main`. |
| Link health | `.github/workflows/links.yml` runs lychee on every README change and weekly. |
| Architecture diagrams | Mermaid blocks in `README.md`, rendered natively by GitHub in light and dark mode. |

All third-party actions are pinned to full commit SHAs (version noted in a comment). Workflow permissions are scoped per file: `contents: write` only for the snake job, `contents: read` for link checks.

The pre-redesign README is preserved at tag `backup/readme-v1`.
