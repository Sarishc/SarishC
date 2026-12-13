<a name="top"></a>

<picture>
  <source media="(max-width: 1011px) and (prefers-color-scheme: dark)" srcset="assets/hero/hero-dark-mobile.svg" />
  <source media="(max-width: 1011px)" srcset="assets/hero/hero-light-mobile.svg" />
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero/hero-dark.svg" />
  <img src="assets/hero/hero-light.svg" width="100%" alt="Sarish Chavan, Full-Stack AI Engineer and zero-to-one product builder. I build complete AI-native products, from the data model to the evaluated AI to the infrastructure that ships it." />
</picture>

<p align="center">
<a href="#products"><b>Products</b></a> · <a href="#ai-engineering"><b>AI engineering</b></a> · <a href="#architecture"><b>Architecture</b></a> · <a href="#activity"><b>Activity</b></a> · <a href="#contact"><b>Contact</b></a>
</p>

<table>
<tr>
<td width="33%" valign="top"><b>2 live products</b><br /><sub><a href="https://heliox-ai.vercel.app">Heliox AI</a> (demo mode) and <a href="https://agentreadyai.app">AgentReady</a></sub></td>
<td width="33%" valign="top"><b>674 tests pass</b><br /><sub>DarwinUX unit suite, run locally 2026-12-06. Heliox unit and integration CI is green. <a href="docs/profile-audit.md#verified-numbers">Method</a></sub></td>
<td width="33%" valign="top"><b>18 / 18 eval cases</b><br /><sub>DarwinUX hypothesis golden set, including prompt-injection and malformed-output cases. <a href="#ai-reliability">Details</a></sub></td>
</tr>
</table>

I'm a full-stack AI engineer who likes the part of a product nobody has figured out yet. I take an idea from a blank repo to something people use. That covers the data model, the API, the interface, the AI that earns its place, and the tests and infrastructure that keep it honest. I work best as a founding or forward-deployed engineer, close to users, owning a product end to end.

## Products

<picture>
  <source media="(max-width: 1011px) and (prefers-color-scheme: dark)" srcset="assets/products/heliox-card-dark-mobile.jpg" />
  <source media="(max-width: 1011px)" srcset="assets/products/heliox-card-light-mobile.jpg" />
  <source media="(prefers-color-scheme: dark)" srcset="assets/products/heliox-card-dark.jpg" />
  <img src="assets/products/heliox-card-light.jpg" width="100%" alt="Heliox AI, GPU cost intelligence for ML teams. Screenshot of the live dashboard in public demo mode with sample data." />
</picture>

**Heliox AI: GPU cost intelligence for ML teams.** Heliox shows which model, team and job is spending the GPU budget, and how much of it sat idle. A Kubernetes agent measures busy vs. allocated GPU-hours, and AWS, GCP and Azure bills feed one attribution engine. Every major metric can show its own formula and inputs. Spend with no agent data is reported as *unmeasured*, never silently estimated.

<sub>**Status:** live in demo mode · unit and integration CI passing · **Stack:** FastAPI · Next.js · PostgreSQL · Redis · Celery · Terraform · Helm<br />
[Open Heliox AI](https://heliox-ai.vercel.app) · [Heliox source](https://github.com/Sarishc/Heliox-AI) · [Heliox architecture](https://github.com/Sarishc/Heliox-AI/blob/main/ARCHITECTURE.md) · [Heliox test suite](https://github.com/Sarishc/Heliox-AI/tree/main/backend/tests) (803 test functions)</sub>

<details>
<summary><b>Watch a Heliox walkthrough</b> (6 screens, local build)</summary>
<br />

<img src="assets/products/demos/heliox-tour.gif" width="100%" alt="Animated tour of Heliox AI: executive overview, 14-day and 30-day GPU spend forecasts, cost analytics, and optimization opportunities. Local build using the app's bundled demo dataset." />

<sub>Recorded from a local build of [Heliox-AI](https://github.com/Sarishc/Heliox-AI) using its bundled demo dataset (the app shows "Demo Data Mode Active"). Sign-in was stubbed with a synthetic team for the recording. No customer data and no cloud credentials were used.</sub>

</details>

<picture>
  <source media="(max-width: 1011px) and (prefers-color-scheme: dark)" srcset="assets/products/agentready-card-dark-mobile.jpg" />
  <source media="(max-width: 1011px)" srcset="assets/products/agentready-card-light-mobile.jpg" />
  <source media="(prefers-color-scheme: dark)" srcset="assets/products/agentready-card-dark.jpg" />
  <img src="assets/products/agentready-card-light.jpg" width="100%" alt="AgentReady, how AI assistants see, cite and rank your brand. Screenshot of the public homepage at agentreadyai.app." />
</picture>

**AgentReady: how AI assistants see, cite and rank your brand.** AgentReady runs the same prompts through ChatGPT, Claude, Gemini, Perplexity and Grok, then shows a company how it is described and what to change. Scans run on durable orchestration, so a scan where one engine fails finishes as *partial* with useful results instead of failing whole.

<sub>**Status:** live · **Stack:** Next.js · tRPC · Prisma (60 models) · PostgreSQL · Clerk orgs · Stripe billing<br />
[Open AgentReady](https://agentreadyai.app) · The source is private; I'm happy to walk through the architecture on a call</sub>

<picture>
  <source media="(max-width: 1011px) and (prefers-color-scheme: dark)" srcset="assets/products/darwinux-card-dark-mobile.jpg" />
  <source media="(max-width: 1011px)" srcset="assets/products/darwinux-card-light-mobile.jpg" />
  <source media="(prefers-color-scheme: dark)" srcset="assets/products/darwinux-card-dark.jpg" />
  <img src="assets/products/darwinux-card-light.jpg" width="100%" alt="DarwinUX, software that proposes its own UX fixes behind human gates. Real terminal output of a local evaluation run: 18 of 18 golden hypothesis cases meet expectations, 13 of 13 failure-handling cases, retrieval recall at 5 of 0.885." />
</picture>

**DarwinUX: software that proposes its own UX fixes, behind human gates.** It turns user telemetry into evidence and researches fixes with a bounded LangGraph graph. Candidate UI changes are tested in a sandbox and then in a controlled experiment. The AI writes schema-validated specs, never source code, and nothing ships without human approval.

<sub>**Status:** open source, research-grade · 674 unit tests and all evaluation commands pass locally · LLM-agnostic, evaluated with a deterministic fake provider · **Stack:** Python · LangGraph · PostgreSQL · pgvector · Next.js<br />
[DarwinUX source](https://github.com/Sarishc/darwin-ux) · [DarwinUX agent architecture](https://github.com/Sarishc/darwin-ux/blob/main/docs/AGENT_ARCHITECTURE.md) · [DarwinUX evaluation strategy](https://github.com/Sarishc/darwin-ux/blob/main/docs/EVALUATION_STRATEGY.md) · [DarwinUX golden sets](https://github.com/Sarishc/darwin-ux/tree/main/backend/tests/evals/golden)</sub>

<details>
<summary><b>Two more products</b>: Engram (open source) and Versionwell (in development)</summary>
<br />

**[Engram](https://github.com/Sarishc/Engram-A-Universal-Memory-Layer-for-LLMs): a memory layer any LLM app can share.** It ingests text, PDFs, images, video and chat exports, and transcribes audio with Whisper. Retrieval re-ranks vector matches by recency and importance, and a knowledge graph (spaCy entity extraction) links what it learns. Switching embedding providers (OpenAI, Google or local) or the completion model (OpenAI, Anthropic or Google) is configuration, not a rewrite.<br />
<sub>**Status:** open source, prototype · 144 pytest tests (CI currently failing) · **Stack:** Python · FastAPI · Chroma or Pinecone · Next.js · [Engram architecture](https://github.com/Sarishc/Engram-A-Universal-Memory-Layer-for-LLMs/blob/main/docs/architecture.md)</sub>

**Versionwell: evidence-backed migrations when APIs change.** It diffs OpenAPI specs to find breaking changes, maps them to the code that uses them, and proposes patches. For npm projects, each patch is validated in a locked-down, offline sandbox on a synthetic patched snapshot before anyone reviews it, and customer code is treated as untrusted throughout.<br />
<sub>**Status:** in development, private. No public demo yet.</sub>

</details>

<details>
<summary><b>Earlier builds</b>: ContextOS · DeltaIQ · Forge AI · NOVA · Trackwise · Video Lakehouse</summary>
<br />

| Project | What it is | Stack |
| :-- | :-- | :-- |
| [ContextOS](https://github.com/Sarishc/ContextOS) | AI layer over internal knowledge, with tool calling | FastAPI · React · FAISS · Gemini |
| [DeltaIQ](https://github.com/Sarishc/DeltaIQ) | Document change intelligence and impact alerts | FastAPI · PostgreSQL · TypeScript |
| [Forge AI](https://github.com/Sarishc/Forge-AI) | Prototype: AI-planned data jobs behind a verifier and human approval; connectors are stubs | TypeScript · Temporal · BullMQ |
| [NOVA Voice AI](https://github.com/Sarishc/NOVA-Voice-AI) | Voice assistant with calendar and email tools | Python · Whisper · OpenAI |
| [Trackwise](https://github.com/Sarishc/Trackwise) | Documents to trackable cases and evidence | Next.js · FastAPI · MinIO |
| [Video Lakehouse](https://github.com/Sarishc/Real-Time-Video-Streaming-Analytics-Lakehouse) | Streaming analytics reference pipeline | Kafka · Spark · Delta Lake |

</details>

<sub><a href="#top">Back to top</a></sub>

## AI engineering

Every capability below links to the code, test or doc that implements it. **Status** says how far it has been verified:
- **Live:** running in a public product.
- **CI:** covered by tests that pass in CI.
- **Run locally:** executed and checked on 2026-12-06.
- **In code:** implemented, but not independently verified.

<details>
<summary><b>Applied AI</b>: products built on LLMs, speech and multimodal input</summary>
<br />

| Capability | Evidence | Status |
| :-- | :-- | :-- |
| Brand visibility analysis across five AI engines | [AgentReady](https://agentreadyai.app) (private source) | Live |
| Structured outputs, validated against a schema and rejected when malformed | [llm/port.py](https://github.com/Sarishc/darwin-ux/blob/main/backend/src/darwin/llm/port.py) · [hypotheses/schema.py](https://github.com/Sarishc/darwin-ux/blob/main/backend/src/darwin/hypotheses/schema.py) | Run locally |
| Tool calling: the model picks and executes actions | [ContextOS gemini_agent.py](https://github.com/Sarishc/ContextOS/blob/main/backend/app/services/gemini_agent.py) · [NOVA tools_email.py](https://github.com/Sarishc/NOVA-Voice-AI/blob/main/backend/llm/tools_email.py) | In code |
| Speech-to-text with Whisper | [NOVA stt_offline.py](https://github.com/Sarishc/NOVA-Voice-AI/blob/main/backend/voice/stt_offline.py) · [Engram video ingest](https://github.com/Sarishc/Engram-A-Universal-Memory-Layer-for-LLMs/blob/main/engram/ingest/video.py) | In code |
| Provider-agnostic LLM layer (OpenAI, Anthropic, Gemini, local) | [Engram providers](https://github.com/Sarishc/Engram-A-Universal-Memory-Layer-for-LLMs/tree/main/engram/providers) | In code |

</details>

<details>
<summary><b>Agentic systems</b>: bounded agents, durable runs, human gates</summary>
<br />

| Capability | Evidence | Status |
| :-- | :-- | :-- |
| Bounded LangGraph research graph with hard step and LLM-call budgets | [research/graph.py](https://github.com/Sarishc/darwin-ux/blob/main/backend/src/darwin/research/graph.py) · [research/budget.py](https://github.com/Sarishc/darwin-ux/blob/main/backend/src/darwin/research/budget.py) | Run locally (unit tests) |
| Human approval gates; the AI cannot touch source, auth, secrets or CI | [Mutation safety rules](https://github.com/Sarishc/darwin-ux/blob/main/docs/MUTATION_SAFETY.md) | Run locally (unit tests) |
| Durable Postgres job queue with leases, retries and a dead-letter queue | [queue/postgres.py](https://github.com/Sarishc/darwin-ux/blob/main/backend/src/darwin/queue/postgres.py) · [worker.py](https://github.com/Sarishc/darwin-ux/blob/main/backend/src/darwin/worker.py) | In code (integration tests not run) |
| Durable multi-step workflows | [Forge AI Temporal workflows](https://github.com/Sarishc/Forge-AI/blob/main/apps/orchestrator/src/workflows.ts) | In code |
| Background jobs for cloud integrations, cost rollups, budgets and Slack alerts | [Heliox Celery tasks](https://github.com/Sarishc/Heliox-AI/tree/main/backend/app/tasks) | In code |

</details>

<details>
<summary><b>Retrieval and memory</b>: RAG that is measured, not assumed</summary>
<br />

| Capability | Evidence | Status |
| :-- | :-- | :-- |
| RAG over product docs in pgvector, with a 26-query retrieval eval (recall@5 = 0.885) | [memory/](https://github.com/Sarishc/darwin-ux/tree/main/backend/src/darwin/memory) · [RAG design](https://github.com/Sarishc/darwin-ux/blob/main/docs/RAG_ARCHITECTURE.md) | Run locally |
| Long-term memory with recency- and importance-weighted re-ranking | [Engram retrieval.py](https://github.com/Sarishc/Engram-A-Universal-Memory-Layer-for-LLMs/blob/main/engram/core/retrieval.py) | In code |
| Knowledge graph built from ingested content | [Engram graph builder](https://github.com/Sarishc/Engram-A-Universal-Memory-Layer-for-LLMs/blob/main/engram/graph/builder.py) | In code |
| Vector search over internal knowledge | [ContextOS vector_store.py](https://github.com/Sarishc/ContextOS/blob/main/backend/app/services/vector_store.py) | In code |

</details>

<a name="ai-reliability"></a>
<details>
<summary><b>AI reliability</b>: evals, grounding and failure handling</summary>
<br />

| Capability | Evidence | Status |
| :-- | :-- | :-- |
| Golden-set evaluations for 9 pipeline stages | [Golden sets](https://github.com/Sarishc/darwin-ux/tree/main/backend/tests/evals/golden) · [Evaluation strategy](https://github.com/Sarishc/darwin-ux/blob/main/docs/EVALUATION_STRATEGY.md) | Run locally: 18/18 hypothesis cases |
| Prompt injection in user evidence is treated as data, not instructions | [hypotheses.json](https://github.com/Sarishc/darwin-ux/blob/main/backend/tests/evals/golden/hypotheses.json) | Run locally |
| Grounding checks: every claim must cite a real evidence chunk and UI component | [hypotheses.json](https://github.com/Sarishc/darwin-ux/blob/main/backend/tests/evals/golden/hypotheses.json) | Run locally: 5/5 component accuracy |
| Typed provider failures (timeout, unavailable, invalid output), never a silent success | [llm/port.py](https://github.com/Sarishc/darwin-ux/blob/main/backend/src/darwin/llm/port.py) | Run locally: 13/13 failure cases |
| Versioned prompts recorded with every decision | [decisions/llm.py](https://github.com/Sarishc/darwin-ux/blob/main/backend/src/darwin/decisions/llm.py) | In code |

</details>

<details>
<summary><b>AI infrastructure</b>: multi-tenancy, tracing, load and deploys</summary>
<br />

| Capability | Evidence | Status |
| :-- | :-- | :-- |
| Tenant isolation and role-based access control | [tenant_context.py](https://github.com/Sarishc/Heliox-AI/blob/main/backend/app/middleware/tenant_context.py) · [rbac.py](https://github.com/Sarishc/Heliox-AI/blob/main/backend/app/auth/rbac.py) · [isolation tests](https://github.com/Sarishc/Heliox-AI/blob/main/backend/tests/test_tenant_isolation.py) | CI |
| OpenTelemetry tracing of LLM and pipeline steps | [DarwinUX observability](https://github.com/Sarishc/darwin-ux/tree/main/backend/src/darwin/observability) · [Heliox observability.py](https://github.com/Sarishc/Heliox-AI/blob/main/backend/app/core/observability.py) | In code |
| Sandboxed evaluation of AI-proposed changes | [DarwinUX sandbox](https://github.com/Sarishc/darwin-ux/tree/main/backend/src/darwin/sandbox) | Run locally (unit tests) |
| Load testing | [Heliox locustfile.py](https://github.com/Sarishc/Heliox-AI/blob/main/load-test/locustfile.py) | In code |
| Infrastructure as code: Terraform modules and a Helm chart | [Terraform](https://github.com/Sarishc/Heliox-AI/tree/main/terraform) · [Helm chart](https://github.com/Sarishc/Heliox-AI/tree/main/charts/heliox) | In code (not auto-deployed) |

</details>

<sub><a href="#top">Back to top</a></sub>

## Architecture

DarwinUX runs as a loop. Evidence goes in, a bounded agent proposes a change, and gates decide whether it ever reaches users.

<picture>
  <source media="(max-width: 1011px) and (prefers-color-scheme: dark)" srcset="assets/architecture/darwinux-loop-dark-mobile.svg" />
  <source media="(max-width: 1011px)" srcset="assets/architecture/darwinux-loop-light-mobile.svg" />
  <source media="(prefers-color-scheme: dark)" srcset="assets/architecture/darwinux-loop-dark.svg" />
  <img src="assets/architecture/darwinux-loop-light.svg" width="100%" alt="DarwinUX evolution loop: telemetry, signals, product memory, LangGraph research graph, decision gate, candidate spec, sandbox evaluation, experiment, human approval, then the next generation or a rollback." />
</picture>

<details>
<summary><b>DarwinUX: trade-offs and failure handling</b></summary>
<br />

- **Bounded graph over a free agent.** A fixed LangGraph topology ends in a decision gate (proceed · review · reject). It's less "autonomous", but every run is explainable and testable.
- **Specs, not code.** The AI proposes a schema-validated UI spec rendered from an allowlist. It cannot touch source, auth, secrets, infra or CI.
- **Durable by default.** Work moves through a PostgreSQL-backed queue with leases. An expired lease is retried, and repeated failures land in a dead-letter queue instead of vanishing.
- **Every stage is evaluated.** Golden sets cover retrieval, hypotheses, decisions, mutations and sandbox output, and runs are traced with OpenTelemetry.
- **Reversible.** Experiments get a bounded traffic share. Promotion needs a human, and rollback restores the previous generation.

</details>

<details>
<summary><b>Heliox AI: system architecture</b></summary>
<br />

GPU usage and cloud bills flow into one attribution engine, and every surface reads from it:

```mermaid
flowchart TB
  A["K8s DaemonSet agent<br/>NVML GPU utilization"] -->|usage snapshots| API
  B["AWS · GCP · Azure<br/>billing exports"] -->|cost snapshots| API
  UI["Next.js app"] --> API
  API["FastAPI · auth · RBAC · rate limiting"] --> ATTR["Attribution engine<br/>idle waste · cost per model"]
  ATTR --> SVC["Forecasts · anomalies · reports"]
  API --- DB[("PostgreSQL · Redis")]
  SVC --> SL["Slack · email alerts"]
  API -.-> OBS["OpenTelemetry · Prometheus · Sentry"]
  API -.-> INFRA["Terraform modules · Helm chart"]
```

- **Unmeasured beats guessed.** Spend without agent data is reported as *unmeasured*, never estimated silently.
- **One engine, many surfaces.** The dashboard, reports, forecasts and alerts all read the same attribution engine, so numbers can't drift apart.
- **Releases are gated.** Production and artifact releases need explicit approval, and dependency scans run in CI.

</details>

<sub><a href="#top">Back to top</a></sub>

## How I build

| Step | What I do | Where to see it |
| :-- | :-- | :-- |
| Discover | Talk to users; find the decision they can't make today | AgentReady's partial-scan design |
| Architect | Pick the smallest system that solves it end to end, and write down the trade-offs | [Heliox architecture](https://github.com/Sarishc/Heliox-AI/blob/main/ARCHITECTURE.md) |
| Build | Ship the data model, API, interface and AI together | Heliox AI, AgentReady |
| Evaluate | Golden sets before prompts change; typed failures over silent ones | [DarwinUX evals](https://github.com/Sarishc/darwin-ux/blob/main/docs/EVALUATION_STRATEGY.md) |
| Ship | CI, gated releases, infrastructure as code | [Heliox CI](https://github.com/Sarishc/Heliox-AI/actions) |
| Iterate | Measure, keep a human at the gates that matter, roll back cleanly | DarwinUX promotion and rollback |

<details>
<summary><b>Stack</b>: every item is used in a product above</summary>
<br />

| Area | Tools |
| :-- | :-- |
| Languages | Python · TypeScript · SQL |
| AI | OpenAI · Anthropic · Gemini APIs · LangGraph · Whisper · pgvector · FAISS |
| Frontend | Next.js · React · Tailwind CSS · tRPC |
| Backend | FastAPI · Node.js · SQLAlchemy · Celery · Temporal |
| Data | PostgreSQL · Redis · Prisma · Kafka · Spark |
| Infra | Docker · Kubernetes · Helm · Terraform · AWS · Vercel |
| Quality | pytest · Playwright · GitHub Actions · OpenTelemetry · Locust |

</details>

<sub><a href="#top">Back to top</a></sub>

## Activity

<picture>
  <source media="(max-width: 1011px) and (prefers-color-scheme: dark)" srcset="assets/activity/shipping-dark-mobile.svg" />
  <source media="(max-width: 1011px)" srcset="assets/activity/shipping-light-mobile.svg" />
  <source media="(prefers-color-scheme: dark)" srcset="assets/activity/shipping-dark.svg" />
  <img src="assets/activity/shipping-light.svg" width="100%" alt="Recently shipped: the latest releases, merged pull requests and feature commits in the featured public repositories, refreshed daily. The same list is available as linked text below." />
</picture>

<details>
<summary><b>The same list as text, with links to each change</b></summary>
<br />

<!-- activity:start -->
- `2026-12-13` **Heliox AI** · merged PR: [HLX-107: refuse Slack webhook URLs aimed at internal or non-Slack hosts (SSRF)](https://github.com/Sarishc/Heliox-AI/commit/46b56432f3cf630a2ceb9a69d312bd7a2d73a0bd)
- `2026-12-13` **Heliox AI** · merged PR: [HLX-088: recommendations show evidence, confidence, $/month and next steps](https://github.com/Sarishc/Heliox-AI/commit/872986381cfbdb4350ad451a8ff424b6ca9b7521)
- `2026-12-08` **Engram** · fix: [Unignore web application library](https://github.com/Sarishc/Engram-A-Universal-Memory-Layer-for-LLMs/commit/ac4179498e2ccb89e2c913c3ee53fb359afaf767)
- `2026-12-08` **Engram** · fix: [Move video and local models to optional extras [S-001]](https://github.com/Sarishc/Engram-A-Universal-Memory-Layer-for-LLMs/commit/cecf8987df4f776b05924a1fe90e4a37370220de)
- `2026-12-07` **ContextOS** · fix: [Npm audit fix for browserslist (GHSA-c83g-rgw3-j3cx) and baseline-browser-mapping](https://github.com/Sarishc/ContextOS/commit/bfaab1bec37a086706166e57f21dbdf226ca897d)
- `2026-09-28` **DarwinUX** · feature: [Add human-gated generation promotion and rollback](https://github.com/Sarishc/darwin-ux/commit/f6db512e98f07644874afe1af76f1fffe5eac6c8)
<!-- activity:end -->

<sub>Generated daily from public data in the featured repositories only. Chores, CI, docs and merge commits are excluded, and "tests" means tests were added, not that a suite ran. Method: [docs/maintenance.md](docs/maintenance.md).</sub>

</details>

<details>
<summary><b>Language mix</b>, last 12 months</summary>
<br />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/activity/languages-dark.svg" />
  <img src="assets/activity/languages-light.svg" width="100%" alt="Language mix across the featured public repositories pushed in the last 12 months." />
</picture>

</details>

<sub><a href="#top">Back to top</a></sub>

## Contact

**Building an AI product and need someone to own it from zero to one?** I work with founders and engineering teams on AI-native products, as a founding, forward-deployed or product-minded software engineer.

**[Message me on LinkedIn](https://www.linkedin.com/in/sarishrchavan)** · [Portfolio](https://sarishchavan.vercel.app)

<sub>Every visual is generated by [scripts](scripts) in this repo, and every number is [reproducible](docs/profile-audit.md#verified-numbers). How it stays current: [maintenance](docs/maintenance.md). <a href="#top">Back to top</a></sub>
