# Maintaining this profile

Everything visual on the profile is generated from code in `scripts/`, using only the Python standard library. The one exception is the flagship cards, which need a local Chromium and ffmpeg.

| Asset | Source | How it updates |
| --- | --- | --- |
| Hero, DarwinUX loop (light, dark, mobile) | `scripts/build_assets.py` (content) + `scripts/brand.py` (tokens) | Edit the data at the top of `build_assets.py`, then run `python3 scripts/build_assets.py`. CI also rebuilds them daily. |
| Product cards `assets/products/<slug>-card-{dark,light}[-mobile].jpg` | `scripts/render_flagships.py` + real captures in `assets/products/src/` and verbatim DarwinUX eval output | **Local only.** Recapture, rerun `python3 scripts/render_flagships.py` (needs `CHROME=` and ffmpeg), and commit. |
| Heliox walkthrough `assets/products/demos/heliox-tour.gif` | Six screens of a local Heliox build with its bundled demo dataset | **Local only.** Recorded once; re-record if the UI changes. |
| Recently shipped (`assets/activity/`) and the linked list in `README.md` | `scripts/generate_activity.py` | `update-profile-assets.yml`, daily at 06:23 UTC |
| Heliox architecture | Mermaid block in `README.md` | Rendered by GitHub; theme-aware |

## Responsive and theme variants

Every image in the README is a `<picture>` with up to four sources:

```html
<source media="(max-width: 1011px) and (prefers-color-scheme: dark)" srcset="…-dark-mobile.svg" />
<source media="(max-width: 1011px)" srcset="…-light-mobile.svg" />
<source media="(prefers-color-scheme: dark)" srcset="…-dark.svg" />
<img src="…-light.svg" />
```

GitHub's README column is narrower than ~700 px below a 1012 px viewport, so mobile variants use a stacked layout with larger type. Facts never live only in an image: product status, stack and links, AI capabilities and the activity list are all Markdown text.

## Activity rules

`generate_activity.py` reads only the **public repositories featured on the profile** (the `FEATURED` set), pushed in the last 365 days. The profile repo is never read, so its automated asset commits never appear as work.

An item counts as "shipped" if it is a published release, a squash-merged PR `(#n)`, or a conventional `feat` / `fix` / `perf` / `refactor` / `security` / `test` commit. `ci`, `chore`, `build`, `docs` and `style` commits, README / licence / metadata changes and merges are dropped. Subjects are shown without their conventional prefix, PR number or internal step labels, and the kind is shown as a separate tag. A `tests` item means tests were added or changed, not that a suite passed. The feed shows the newest 6, with at most 2 per repository. The output has no timestamps, so unchanged data produces no diff and no commit.

## Workflows

| Workflow | Trigger | Permissions | What it does |
| --- | --- | --- | --- |
| `update-profile-assets.yml` | daily · push to `scripts/**` · manual | `contents: write` | Rebuilds the SVGs and the README activity list, validates them, and commits only if `assets/` or `README.md` changed (`[skip ci]`) |
| `validate-profile.yml` | push · PR · weekly · manual | `contents: read`, no persisted credentials | SVG XML and `<title>`, missing files and anchors, image alt text, credential patterns, and dead links (lychee) |

All third-party actions are pinned to full commit SHAs, with the version noted in a comment. The only secret used is the built-in `GITHUB_TOKEN`, which is never printed or written to disk.

## Checks before publishing

```bash
python3 scripts/build_assets.py
GITHUB_TOKEN=$(gh auth token) python3 scripts/generate_activity.py
python3 scripts/validate_profile.py
```

Then preview the branch at `github.com/Sarishc/SarishC/tree/<branch>` at 1440, 1280, 768, 390, 375 and 320 px, in light and dark mode.

## Honesty rules

- Numbers only appear if they can be reproduced. The method is in [profile-audit.md](profile-audit.md#verified-numbers).
- Screenshots are real captures, captioned with their source. Demo data is labeled as demo data.
- Products without a public UI are shown through real artefacts (verbatim evaluation output) or labeled diagrams, never mock screenshots.
- Test counts are labeled as either test functions (written) or passing tests (executed, with date and place).

Earlier versions are preserved at tags `backup/readme-v1` (original), `backup/readme-v2-pre` (first redesign) and `backup/profile-v2` (the v2 profile, including its assets).
