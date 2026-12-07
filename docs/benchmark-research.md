# GitHub Profile README: Benchmark Research

Research for the redesign of the `Sarishc` profile README (AI engineer, full-stack builder who takes products from zero to one). Done 2026-12-06. All profiles were rendered logged out on github.com at 1280px. Five were also checked at 390px or in dark mode (`prefers-color-scheme: dark`). README sources came from `gh api repos/<u>/<u>/readme`. Screenshots are saved outside the repo in `/private/tmp/claude-501/s/660170142374/scratchpad/bench/` as `<user>-1280.jpeg`, `<user>-390.jpeg`, `*-dark.jpeg`, `site-*.jpeg`, plus the contact sheets `sheet-*.jpeg`.

---

## 1. Which profiles exist

| Profile | Account | Profile README | Note |
|---|---|---|---|
| abhisheknaiidu | yes | yes | Author of the big curated list |
| DenverCoder1 | yes | yes (29 KB, 130 `<img>`) | Maximalist reference |
| Anmol-Baranwal | yes | yes | Content and writing focus |
| sindresorhus | yes | yes | Retro GIF parody |
| torvalds | yes | **no** | Pinned repos and contribution graph only |
| timlrx | yes | **no** | No `timlrx/timlrx` repo |
| leerob | yes | **no** | Repo removed. Bio only |
| antfu | yes | yes | One nav line |
| bradtraversy | yes | **no** | Repo removed |
| anuraghazra | yes | yes | His own stats card is broken |
| Platane | yes | yes | Just the snake |
| liyasthomas | yes | yes | Founder timeline |
| ryo-ma | yes | yes | Trophy and stats images all broken |
| karpathy | yes | yes (1 line) | Pinned repos do the work |
| swyx | **no public user** | none | Account not found via API |
| hwchase17 | yes | **no** | |
| jxnl | yes | yes | Plain text, founder and investor tone |
| simonw | yes | yes | Action-built three-column feed |
| rauchg | yes | yes | Old npm joke README |
| **transitive-bullshit** (added) | yes | yes | Best product presentation in this set |
| **Shubhamsaboo** (added) | yes | yes | Story of an AI agent builder |
| rasbt, patrickloeber, cassidoo (added) | yes | yes | Plain prose with link lists |
| abhisheknaiidu/awesome-github-profile-readme | list | ~31.7k stars, active | Mostly "more is more" examples from 2020–22 |
| beydemirfurkan/awesome-github-profile | list | ~20 stars, active | Design-led SVG template kit, much more current taste |

Most of the best-known engineers have **no profile README at all** (torvalds, leerob, hwchase17, bradtraversy, timlrx). For famous people the pinned repos carry the profile. Someone without that fame has to earn the attention the README asks for.

---

## 2. Profile notes

### transitive-bullshit (Travis Fischer, AI/agents founder): **top benchmark**
- **First impression:** reads like a product portfolio, not a résumé. A one-line tagline, then a 2-column grid of large image cards.
- **Hero:** none. The work is the hero, which is a bold choice and it works.
- **Project discovery:** sections for "Recent projects", "Recent video projects" and "Popular projects". Each card is a committed `.webp` with a screenshot, title, one-line pitch, star count, language bars and date, wrapped in a link to the repo. The `alt` text repeats all of that metadata, which keeps it accessible.
- **Dynamic content:** cards come from `scripts/generate.ts` (takumi-js + sharp → webp) and are committed. No third-party runtime service, so nothing breaks.
- **Mobile:** the `width="47%"` pairs shrink cleanly into 2 small columns at 390px.
- **Light/dark:** card art is dark and reads well on both themes.
- **Memorable:** it looks like an App Store shelf of things he shipped.
- **Adapt:** product cards generated at build time and committed, with rich `alt` text. Use a 2-up grid with percentage widths.

### simonw (Simon Willison): **best "living" profile**
- One sentence of context, then a 3-column `<table>`: recent releases, blog posts and TIL entries. A GitHub Action rewrites the content between comment markers. A small "Build README: passing" badge sits at the bottom.
- **Credibility:** dated, frequent releases show he keeps shipping without any claim being made.
- **Mobile:** the 3-column table gets cramped at 390px, so text wraps heavily.
- **Adapt:** Action-generated "recently shipped" lists that use real dates. Cap it at 2 columns, or stack the lists, to keep mobile readable.

### jxnl (Jason Liu)
- Plain Markdown: name H1, role at OpenAI, the Instructor library, then short "Investing" and "Previously" sections. No images.
- **Credibility through specifics:** named companies and a concrete outcome (the library was cited as inspiration for an OpenAI feature).
- **Adapt:** a calm, essay-like voice. One concrete proof per claim.

### Shubhamsaboo (Shubham Saboo, AI agents)
- H1 greeting, then a short builder-philosophy paragraph and a "Lately, I've been working on" bullet list. It works as a now-page.
- **Credibility:** a single headline metric (100+ projects, 136K+ stars).
- **Adapt:** a "Now building" block that names current AI themes (agents, evals, MCP). Lead with the method ("build the smallest useful version, test end to end").

### karpathy
- A one-line README. The pinned repos (nanoGPT, llm.c, micrograd) carry the profile, and one of them is a gist that shows code.
- **Lesson:** pinned repos are part of the design. Curate them alongside the README.

### DenverCoder1 (Jonah Lawrence)
- **First impression:** dense and polished in a maximalist way. A typing-SVG hero, an icon row, a row of shields.io counters, sponsor tiers, then 3×3 grids of dark repo cards.
- **Progressive disclosure:** four `<details>` sections (YouTube, Tools, Stats, Badges) keep the page from running endlessly.
- **Reliability:** he self-hosts `github-readme-stats` on his own Vercel deployment, so his cards render while the public instance fails for others.
- **Mobile:** the typing SVG is clipped to a single letter at 390px. The 3-column card grid collapses into one long column of ~18 cards.
- **Light/dark:** the repo cards are hard-coded dark and look like dark slabs on light GitHub.
- **Adapt:** `<details>` for secondary material. **Avoid:** fixed-width animated SVGs and 80+ badges.

### Anmol-Baranwal
- **Hero:** a dark banner image ("Full Stack Developer" in script with tool icons), a visitor counter, then 6 shields.io social badges.
- **Best section:** a list of articles with **reach proof** under each link, e.g. "100k+ views · Viral on Dev.to".
- **Light/dark:** the banner is a fixed dark JPEG. It works in dark mode and looks like a black box in light mode.
- **Adapt:** a short proof line under each project ("used by…", "N users", "deployed at…"). **Avoid:** visitor counters and social badge walls.

### liyasthomas (Hoppscotch founder)
- Two sentences of intro, then a long bullet **timeline** of milestones: seed round, 1M users, 50k stars, awards.
- **Credibility:** high. Every bullet links to proof.
- **Weakness:** no hierarchy or dates, so the list becomes a wall.
- **Adapt:** a compact dated timeline of milestones (3–5 items), each with a link.

### antfu
- Only a centered `<samp>` nav line linking to his site, blog, talks and so on. The pinned repos below carry the rest.
- **Adapt:** a monospace nav row in `<samp>`/`<sub>`. It is restrained and reads as engineered, not decorated.

### Platane
- The README is just the contribution-grid snake, inside a `<picture>` with dark and light sources. Both themes rendered correctly in testing.
- **Adapt:** the technique (Action-generated SVG with theme variants published to an `output` branch), not the snake itself, which is now a cliché.

### sindresorhus
- A deliberate parody of GeoCities: an "under construction" banner, hit counter and flames GIFs. It is funny because he is famous.
- **Lesson:** personality only lands once credibility is already established. Don't copy it.

### abhisheknaiidu
- Waka-time block reads "No activity tracked". The `github-readme-stats` image is **broken** and renders only its alt link. A Todoist stats block and a Buy-Me-a-Coffee button complete the page.
- **Lesson:** activity widgets go stale and then signal neglect.

### anuraghazra
- An image header with tech icons inside `<code>`. **His own `github-readme-stats` card is broken** on the public Vercel instance, as is a second image.
- **Lesson:** even the creator of the most-used stats widget can't keep the shared instance up. Don't depend on shared third-party image APIs.

### ryo-ma
- The `github-profile-trophy` and stats images were **all broken**, so the page showed a heading and three broken-image icons.
- **Strongest anti-pattern evidence in the set.**

### torvalds, leerob, hwchase17, bradtraversy, timlrx
- No README. Pinned repos, the contribution graph and the bio carry the profile. torvalds is the cleanest "default GitHub" page there is.

### rauchg, rasbt, cassidoo, patrickloeber
- rauchg: a 2015-era npm joke, mostly stale. rasbt and cassidoo: friendly prose plus link lists. This is the low-risk baseline.

---

## 3. Design language of product companies

| Site | Typography | Hierarchy and color | Motion | Product presentation | Takeaway for the README |
|---|---|---|---|---|---|
| **Linear** | Tight neutral sans, large, two-line headline | Near-black background, grey secondary text, almost no color | Subtle | A real app UI screenshot under the hero | Show the product UI, not icons. Dark, quiet, precise |
| **Vercel** | Big light sans headline, small 3-line supporting copy | White background, one black triangle, logo strip of customers | Minimal | Logos as proof | One strong mark plus proof logos. Lots of white space |
| **Stripe** | Medium-weight sans. Headline then continuation in a muted accent | One gradient ribbon, purple CTA | Gradient motion only | A live metric ("Global GDP running on Stripe: x%") | One live, verifiable number beats ten badges |
| **Raycast** | Bold centered sans, short tagline | Black, one primary action, small mono install hint | Restrained | Install command in monospace | Mono "how to try it" line under each product |
| **Anthropic** | Serif-leaning editorial display text | Warm off-white, earth tones, large calm image | None | Long-form statement of mission | An editorial voice. A mission sentence reads as senior |
| **Resend** | Large serif headline, small sans body | Black with soft light gradient | Very slow ambient | Two CTAs (one text-only) | A serif/sans pair. One primary link, one secondary |

**Shared traits:** a single headline idea, one accent color at most, a muted secondary tier of text, real product imagery or real numbers instead of decoration, and almost no motion. Light and dark are both deliberately designed.

---

## 4. Anti-patterns observed

| Anti-pattern | Where seen | Why it hurts |
|---|---|---|
| Broken third-party image APIs (readme-stats, trophies) | ryo-ma, anuraghazra, abhisheknaiidu | Broken images signal neglect. Shared Vercel instances are rate-limited |
| Badge walls (60+ shields) | DenverCoder1, Anmol | Visual noise, every badge equal weight, slow over camo |
| Visitor counters / hit counters | Anmol, DenverCoder1 | Vanity metric, no credibility |
| Stale activity widgets ("No activity tracked", 0 tasks today) | abhisheknaiidu | Advertises inactivity |
| Fixed-width animated typing SVG | DenverCoder1 | Clipped to one character at 390px |
| Hard-coded dark images | Anmol banner, DenverCoder1 cards | Black boxes in light mode (the logged-out default is light) |
| Wide multi-column `<table>` | simonw (3 cols) | Cramped on mobile |
| "Hi 👋 I'm X" + emoji-bullet "About me" | many | Generic, interchangeable, says nothing |
| Long undated lists | liyasthomas | No hierarchy, so the reader skims past |

---

## 5. GitHub renderer constraints observed

- **No JS, no `<style>`, no `style=""` attributes.** Allowed layout tools: `align`, `width`/`height`, `<table>`, `<p align>`, `<div align>`, `<sub>`/`<sup>`, `<samp>`, `<kbd>`, `<details>`/`<summary>`, `<picture>`/`<source>`.
- **Animation is image-only:** animated SVG (SMIL/CSS inside the SVG file), GIF or WebP. SVGs embedded via `<img>` run sandboxed: no scripts, no external fonts unless embedded, no links inside the SVG.
- **Camo proxy:** every external image is fetched through `camo.githubusercontent.com` and cached. Slow or flaky origins render as broken images (seen four times). Committed assets in the repo are the most reliable.
- **Theme awareness:** `<picture><source media="(prefers-color-scheme: dark)" srcset=…>` works. Platane's dark and light sources switched correctly. The older `#gh-dark-mode-only` URL fragment also works but is less clean.
- **Mobile layout:** at 390px the README renders *below* the avatar, bio and achievements, so it starts roughly one screen down. Percentage widths (`width="47%"`, `width="100%"`) scale. Fixed pixel widths and multi-column tables don't.
- **Logged-out default is light theme.** Design light first, then verify dark.
- **Anchors:** headings get auto IDs (`#featured-products`), so an in-page nav works. Emoji in headings complicates the IDs.
- **Pinned repos sit directly under the README.** They are effectively the README's last section.
- **`<details>` is collapsed by default** and does not expand on its own, so put critical content outside it.

---

## 6. Synthesis: patterns for an AI product engineer

### Patterns to use (all compatible with GitHub's renderer)

1. **Theme-aware hero via `<picture>`.** A committed SVG with light and dark variants, with the name, one positioning line and a small Linear/Vercel-style mark. No typing animation. If there is motion, use one slow SVG fade under 3s and make it safe at `width="100%"`.
2. **Lead with one claim backed by one proof.** For example, a single sentence on what you build, then a line of 2–3 real, verifiable numbers ("~750 tests · 3 clouds · live multi-tenant SaaS"), in the spirit of Stripe's live metric and jxnl's specificity.
3. **Linked product cards, generated at build time** (the transitive-bullshit pattern). Each card is a committed WebP/SVG showing a UI screenshot, name, one-line pitch and stack, wrapped in a link to the live product or repo. Lay them out 2-up with `width="48%"`, include dark/light variants, and put the full metadata in `alt`.
4. **A mono "try it" line under each product.** A `<sub><samp>` row along the lines of: live · repo · case study, like Raycast's install hint and antfu's nav.
5. **`<samp>` nav row** near the top linking to anchors (Products · AI systems · Architecture · Writing · Contact). It looks engineered and doubles as a table of contents.
6. **Action-generated "Recently shipped" list** (simonw pattern). A GitHub Action rewrites the text between `<!-- shipped:start/end -->` markers with real dated releases, commits or posts. Keep it to 5 items, 1–2 columns.
7. **Action-generated SVG data viz with theme variants** (the Platane technique). Instead of a snake, make something meaningful, such as a tiny "LLM eval scores over time" or "shipping cadence" sparkline. Render it in your own Action to an `output` branch so no third-party API is involved.
8. **Self-hosted or committed stats only.** If you show GitHub stats at all, generate the SVG in your own workflow (or self-host as DenverCoder1 does) and commit it. Never hot-link the shared `github-readme-stats.vercel.app`.
9. **An architecture diagram as a product artifact.** Use a theme-aware SVG, or a Mermaid code block (GitHub renders Mermaid natively, so it is text-based and theme-aware for free), showing one real system: agent → tools → retrieval → evals → observability. This shows AI engineering depth better than a list of logos.
10. **`<details>` for depth.** Keep full stack, older projects, talks and writing in collapsed sections (DenverCoder1's pattern). The page above the fold stays short.
11. **A compact dated milestone timeline** (liyasthomas, tightened). 3–5 dated rows in a 2-column table (date | milestone + link).
12. **A "Now building" block** (Shubhamsaboo). 3 bullets naming current AI themes. It signals momentum and is cheap to keep current.
13. **Stack as a grouped text table, not a logo wall.** Use columns such as "AI systems / Product / Infra", each with 4–6 named tools as plain text or small monochrome icons. Show *how* the tools are used, not just which ones.
14. **Curated pinned repos as the closing section.** Pin the 6 repos that match the cards so the README and pins tell one story, as karpathy's do.
15. **Editorial voice and one accent color.** Anthropic/Resend-style restraint: neutral greys plus one accent used consistently across hero, cards and diagrams. Skip emoji bullets.

### Anti-patterns to avoid

1. Hot-linked third-party stat, trophy or streak cards (4 broken examples observed).
2. Badge and shield walls, social badge rows, and visitor or hit counters.
3. Typing-SVG heroes and other fixed-width animated text that clips on mobile.
4. Images that only work on dark backgrounds, without a `<picture>` light variant.
5. Wakatime, Todoist or "this week" widgets that can show zero activity.
6. 3+ column tables or a 3×3 card grid that collapses into a very long column on phones.
7. A generic "Hi 👋 I'm…" opener and an emoji-bullet "About me" with no proof.
8. Long, undated achievement lists with no hierarchy.

### Pre-ship checklist
- Rendered logged out at 1280px **and** 390px, in light **and** dark.
- Every image is committed to the repo or produced by your own Action. No unknown external origins.
- Every image has descriptive `alt` text, and every card is a link.
- Above the fold at 1280px: name, positioning, proof numbers and the first row of product cards.
- Nothing critical is hidden in `<details>`.
