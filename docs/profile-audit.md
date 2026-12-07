# Profile audit

Audited 2026-12-06 against public GitHub data and local clones of the flagship repositories. Nothing in this audit was changed in the audited repositories. Items that need the owner's decision are listed under [Flags](#flags-for-the-owner).

## Verified numbers

Every number shown on the profile (v3) can be reproduced with the commands below. "Passing" means a suite was executed; "test functions" means tests that are written, counted but not run.

| Claim on the profile | Value | How it was established | Source |
| --- | --- | --- | --- |
| Live products | 2 | Publicly reachable production URLs: `heliox-ai.vercel.app` (sign-in and demo mode) and `agentreadyai.app` | HTTP 200 on 2026-12-06 |
| DarwinUX tests pass | 674 | `make test` (unit suite) on darwin-ux `a36d978`: **674 passed, 245 deselected** (integration tests need Postgres and were not part of this run) | local run, 2026-12-06 |
| DarwinUX golden hypothesis cases | 18 / 18 | `make hypothesis-eval` with the deterministic fake provider: cases_meeting_all_expectations 18/18, failure_handling 13/13, component_accuracy 5/5 | local run, 2026-12-06, isolated Postgres 17 + pgvector |
| DarwinUX retrieval recall@5 | 0.885 | `make memory-eval`, 26 golden queries, `standard` chunker (149 chunks): P@5 0.469 · R@5 0.885 · MRR 0.626 | same run |
| Heliox CI | passing | GitHub Actions `CI` on `main` @ `177ea6a`: lint, type check, unit tests, integration tests, frontend build, GPU agent, dependency scan all green | [Actions](https://github.com/Sarishc/Heliox-AI/actions) |
| Heliox test functions | 799 | `def test_` functions in `test_*.py` files on `177ea6a` (backend 761, GPU agent 21, CLI 17). Corrected on 2026-12-07: the earlier 803 also counted four API route handlers named `test_*` | count, not a run |
| Engram test functions | 144 | `def test_` functions in `tests/test_*.py` on `9c9aca6`, plus 16 Playwright tests in 4 spec files. Corrected on 2026-12-07: the earlier 161 also counted 3 conftest fixtures, an example and a smoke script. Engram's CI is currently **failing**, so the profile does not claim these pass | count, not a run |

```bash
# darwin-ux, with a local Postgres (pgvector) on the port in .env
make migrate && make test && make memory-ingest && make memory-eval && make hypothesis-eval
```

Numbers the profile deliberately avoids: users, revenue or adoption figures (none are public), and GitHub stars or contribution totals (they say nothing about product quality).

## Repository classification

Status is what the code and deployments show, not what a README claims.

| Repository | Visibility | Status | Evidence | On profile |
| --- | --- | --- | --- | --- |
| Heliox-AI | public | **Live product** | Vercel deployment, Terraform/Helm, 4 CI workflows, OTel/Prometheus/Sentry, 799 tests | flagship card, real screenshot (demo mode, labeled) |
| AgentReady | private | **Live product** | agentreadyai.app; Next.js, tRPC, Prisma (60 models), Clerk, Stripe, durable scan state machine | flagship card, homepage screenshot; source stays private |
| darwin-ux | public | **Open-source system, research-grade** | LangGraph graph, pgvector, lease-based durable queue, 674 unit tests passing locally, 11 golden sets | featured card (real eval output) + animated architecture |
| Engram-A-Universal-Memory-Layer-for-LLMs | public | **Open-source library/service, prototype** | pluggable LLM and vector providers, recency/importance re-ranking, knowledge graph, 144 pytest tests (CI failing) | collapsed text entry |
| versionwell | private | **In development** | early private codebase | collapsed text entry, labeled "in development, private"; no screenshots |
| ContextOS, DeltaIQ, Forge-AI, NOVA-Voice-AI, Trackwise, Real-Time-Video-Streaming-Analytics-Lakehouse | public | Earlier builds / prototypes | working code, smaller scope | "Earlier builds" table |
| Continuum-AI, Continuum-AI-Mobile-Application-, Lokl, RAG-Chatbot, AI-Ready-Data-Platform…, AI-Agent-for-Project-Management, Stratify-AI, Apply-AI, FamilyOS | public | Prototypes / experiments | varying completeness | not featured; can appear in the live activity feed |
| Notebook and BI analyses (Airbnb, Climate, Covid trade, EV market, International debt, Tesla LSTM, Marketing Power BI, Job market) | public | Learning / analysis projects | Jupyter notebooks, dashboards | not featured |
| Forks (ECC, MLOS, typeorm, career-ops, free-claude-code, …) | public | Forks, not original work | `fork: true` | excluded everywhere, including activity |
| SarishC | public | This profile | — | excluded from activity so asset refreshes never count as work |

## Flags for the owner

Items 2–4 were not changed, because each is outside the profile scope or needs your decision.

1. **Stratify-AI tracked `.env` and `frontend/.env` in a public repository.** `frontend/.env` held non-placeholder values for `ENCRYPTION_KEY`, `JWT_SECRET_KEY` and `POSTGRES_PASSWORD`; values were not read into this audit. **Resolved 2026-12-06** with the owner's approval in [Stratify-AI#1](https://github.com/Sarishc/Stratify-AI/pull/1), which stops tracking both files. They remain in git history, so rotate those secrets anywhere they were used. A history rewrite was not done.
2. **City-Scale-Real-Time-Traffic-Mobility-Intelligence-Platform** is an empty repository (size 0). Its description claims "processing 5M+ events/day with <10s latency". Recommended: add the code or reword the description; it is not referenced on the profile.
3. **Electric-Vehicle-s-Market-Size-Analysis…**: the description begins with a pasted AI-assistant preamble ("Here's a version under 350 characters:").
4. **schavan-fb315c8b-…** and **dynamo-log-report-fixed** look like assessment or scratch repositories. Consider whether they should be public.

## Before score (v1 profile, main @ v1)

| Category | Weight | v1 | Why |
| --- | --: | --: | --- |
| First impression and visual quality | 15 | 9 | Hero SVG and illustrated cards, but a long wall of text below the fold |
| Personal branding | 10 | 7 | Clear positioning line; generic section headings |
| Product showcase | 15 | 9 | Five products, but no real screenshots and 4-paragraph descriptions |
| AI engineering credibility | 15 | 11 | Capability → project table with real evidence |
| Zero-to-one product ownership | 10 | 7 | Lifecycle graphic with no project examples |
| Interactivity and navigation | 10 | 3 | No navigation; two `<details>` blocks |
| Full-stack engineering credibility | 10 | 8 | Broad stack table backed by products |
| Architecture and engineering evidence | 5 | 4 | Two Mermaid diagrams |
| Mobile and theme compatibility | 5 | 3 | Product SVGs dark-only; long tables on mobile |
| Performance and maintainability | 5 | 4 | Generator script, snake and link-check workflows |
| **Total** | **100** | **65** | |

The after scores are in [v2](#after-score-v2) and [v3](#after-score-v3).

## After score (v2)

Measured on the live profile (logged out) at 1440, 1280, 768 and 390 px, in light and dark mode, on 2026-12-06.

| Category | Weight | v1 | v2 | Evidence |
| --- | --: | --: | --: | --- |
| First impression and visual quality | 15 | 9 | 13 | Compact theme-aware hero; one design system across 20 generated assets |
| Personal branding | 10 | 7 | 9 | Positioning line, bio, hero and CTA tell one story |
| Product showcase | 15 | 9 | 13 | Two real screenshots with source captions, DarwinUX featured, rest collapsed. Not 15: three products have illustrations only |
| AI engineering credibility | 15 | 11 | 13 | Capability map tagged to projects, with 7 evidence links to code and docs |
| Zero-to-one product ownership | 10 | 7 | 9 | Lifecycle with a real project per step; 2 live products |
| Interactivity and navigation | 10 | 3 | 8 | 7 working nav anchors, 5 `<details>` blocks, back-to-top. Limited by GitHub (no JS) |
| Full-stack engineering credibility | 10 | 8 | 9 | Stack of 34 items, every one backed by a product |
| Architecture and engineering evidence | 5 | 4 | 5 | Animated DarwinUX loop + trade-offs; Heliox Mermaid + design decisions |
| Mobile and theme compatibility | 5 | 3 | 4 | `<picture>` light/dark verified. Text inside graphics is small at 390 px (GitHub scales images to the column) |
| Performance and maintainability | 5 | 4 | 5 | Stdlib generators, daily workflow that commits only on change, validator in CI |
| **Total** | **100** | **65** | **88** | |

| Test | Result |
| --- | --- |
| 3 s: identity | Pass. The hero states name, role and promise |
| 10 s: strongest products | Pass. Heliox is the first section, AgentReady second |
| 30 s: skills and experience | Pass. Snapshot, intro, capability map and stack are all visible without expanding |

## After score (v3)

Measured on the live profile (main @ 24d93cc, logged out) on 2026-12-07 at 320, 390, 768 and 1280 px, in light and dark mode. At every combination the correct `<picture>` variant loaded, 9 of 9 images rendered, and page and README overflow were 0 px.

| Category | Weight | v2 | v3 | Evidence |
| --- | --: | --: | --: | --- |
| First impression and visual quality | 15 | 13 | 14 | Hero with a proof row (2 live products · 674 tests · 18/18 evals) above the fold |
| Personal branding | 10 | 9 | 9 | Unchanged positioning; keywords added to the intro |
| Product showcase | 15 | 13 | 14 | All three flagship cards are real captures, including verbatim DarwinUX eval output, plus a Heliox walkthrough GIF. Not 15: AgentReady shows its homepage only |
| AI engineering credibility | 15 | 13 | 14 | 5 categories, every row links to code and carries a verification status. Not 15: many rows are "In code" only |
| Zero-to-one product ownership | 10 | 9 | 9 | "How I build" table with a real example per step |
| Interactivity and navigation | 10 | 8 | 8 | Nav anchors, 10 `<details>` blocks, back-to-top. Still limited by GitHub (no JS); the interactive version is the local prototype |
| Full-stack engineering credibility | 10 | 9 | 9 | Stack table collapsed; every item backed by a product |
| Architecture and engineering evidence | 5 | 5 | 5 | DarwinUX loop + trade-offs; Heliox Mermaid with corrected infra wording |
| Mobile and theme compatibility | 5 | 4 | 5 | Dedicated mobile variants for the hero, cards and diagrams; verified down to 320 px |
| Performance and maintainability | 5 | 5 | 5 | Fewer assets, activity feed filtered to substantive changes, validator passes |
| **Total** | **100** | **88** | **92** | |

Review passes (2026-12-07):
- **Accuracy:** every number in the README was rechecked against its source. Heliox CI on main is green (the separate "Deploy to AWS" workflow fails, and the README does not claim automatic deploys). DarwinUX has 9 golden-set files.
- **Recruiter skim:** name, role, proof and the first product are all visible within one 1280 px screen.
- **Accessibility:** every image has descriptive alt text; the activity graphic has a linked text equivalent; link texts are unique. Known nit: the proof row uses `<h3>` inside a table before the first `<h2>`.
| 2 min: architecture and AI depth | Pass. DarwinUX loop, trade-offs, Heliox architecture, eval and safety docs |
| 5 min: code, docs, demos | Pass. Live, source and architecture links on every public product |
