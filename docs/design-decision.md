# Design decision — profile v2

Three directions were mocked up in [`concepts/concepts.html`](concepts/concepts.html) (rendered: [`concepts/concepts.jpg`](concepts/concepts.jpg)).

| Criterion (1–5) | A · AI Product Engineer | B · Command Center | C · Founding Engineer |
| --- | :-: | :-: | :-: |
| Visual impact | 3 | 4 | 3 |
| Professionalism | 5 | 3 | 4 |
| Technical credibility | 3 | 5 | 3 |
| Recruiter readability (30 s) | 4 | 4 | 3 |
| Product discoverability | 5 | 2 | 4 |
| Interaction quality (within GitHub) | 3 | 4 | 3 |
| Mobile usability | 5 | 3 | 4 |
| GitHub compatibility | 5 | 4 | 5 |
| **Total / 40** | **33** | **29** | **29** |

## Decision: A as the frame, B as the proof layer, C as the narrative

- **From A** — a compact hero, a single nav row, and products as the centrepiece. Products appear before any stats.
- **From B** — a four-card snapshot with verified numbers only, a capability map that links each capability to the project that proves it, and three live-data cards (shipping feed, language mix, contribution snake). No stats wall.
- **From C** — real screenshots for the two live products, a lifecycle where every step points to a real project, and a direct "Have something ambitious to build?" close.

## Rules that came out of the comparison

1. Anything a recruiter needs in 30 seconds stays visible: identity, products, contact. Depth goes into `<details>`.
2. Every number on the page is reproducible (see [profile-audit.md](profile-audit.md#verified-numbers)).
3. Each image is one link; separate actions (Live · Code · Architecture) are separate text links.
4. Graphics carry structure; prose stays at one or two lines per block.
