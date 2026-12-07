# Maintaining this profile

Everything visual on the profile is generated from code in `scripts/`, using only the Python standard library. The one exception is the flagship cards, which need a local Chromium and ffmpeg.

| Asset | Source | How it updates |
| --- | --- | --- |
| Hero, nav pills, snapshot, capability map, stack, lifecycle, DarwinUX loop, secondary product cards, CTA | `scripts/build_assets.py` (content) + `scripts/brand.py` (tokens) | Edit the data blocks at the top of `build_assets.py`, then run `python3 scripts/build_assets.py`. CI also rebuilds them daily. |
| Flagship cards `assets/products/{heliox,agentready}-card.jpg` | `scripts/render_flagships.py` + real captures in `assets/products/src/` | **Local only.** Recapture a screenshot, replace the file in `src/`, run `python3 scripts/render_flagships.py` (needs `CHROME=` and ffmpeg), and commit. |
| Recently shipped, language mix (`assets/activity/`) | `scripts/generate_activity.py` | `update-profile-assets.yml`, daily at 06:23 UTC |
| Contribution snake | Platane/snk | `snake.yml`, daily. Publishes to the `output` branch, never to `main` |
| Architecture (Heliox) | Mermaid block in `README.md` | Rendered by GitHub; theme-aware |

## Activity rules

`generate_activity.py` reads **public, non-fork repositories owned by the profile user**, pushed in the last 365 days. The profile repo itself is excluded, so its automated asset commits never appear as work.

A commit counts as "shipped" if its subject is a conventional `feat` / `fix` / `perf` / `refactor` / `security` commit or a squash-merged PR `(#n)`. Docs, README, licence, metadata and merge commits are dropped. The feed shows the newest 6, with at most 2 per repository. The output has no timestamps, so unchanged data produces no diff and no commit.

## Workflows

| Workflow | Trigger | Permissions | What it does |
| --- | --- | --- | --- |
| `update-profile-assets.yml` | daily · push to `scripts/**` · manual | `contents: write` | Rebuilds the SVGs, validates them, and commits only if `assets/` changed (`[skip ci]`) |
| `validate-profile.yml` | push · PR · weekly · manual | `contents: read`, no persisted credentials | SVG XML and `<title>`, missing files and anchors, image alt text, credential patterns, and dead links (lychee) |
| `snake.yml` | daily · manual | `contents: write` (to `output` only) | Contribution-graph animation |

All third-party actions are pinned to full commit SHAs, with the version noted in a comment. The only secret used is the built-in `GITHUB_TOKEN`, which is never printed or written to disk.

## Checks before publishing

```bash
python3 scripts/build_assets.py
GITHUB_TOKEN=$(gh auth token) python3 scripts/generate_activity.py
python3 scripts/validate_profile.py
```

Then preview the branch at `github.com/Sarishc/SarishC/tree/<branch>` at 1440, 768 and 390 px, in light and dark mode.

## Honesty rules

- Numbers only appear if they can be reproduced. The method is in [profile-audit.md](profile-audit.md#verified-numbers).
- Screenshots are real captures, captioned with their source. Demo data is labeled as demo data.
- Products without a public UI get **labeled architecture illustrations**, never mock screenshots.

Pre-redesign READMEs are preserved at tags `backup/readme-v1` (original) and `backup/readme-v2-pre` (the first redesign).
