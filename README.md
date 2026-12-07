<a name="top"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero/hero-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/hero/hero-light.svg" />
  <img src="assets/hero/hero-dark.svg" width="100%" alt="Sarish Chavan — I build AI products from 0 to 1. Full-Stack AI Engineer, Product Builder, Systems Thinker." />
</picture>

<p align="center">
  <a href="#products"><img src="assets/nav/products.svg" height="34" alt="Products" /></a>
  <a href="#ai-engineering"><img src="assets/nav/ai.svg" height="34" alt="AI Engineering" /></a>
  <a href="#architecture"><img src="assets/nav/architecture.svg" height="34" alt="Architecture" /></a>
  <a href="#stack"><img src="assets/nav/stack.svg" height="34" alt="Technical Stack" /></a>
  <a href="#activity"><img src="assets/nav/activity.svg" height="34" alt="GitHub Activity" /></a>
  <a href="https://sarishchavan.vercel.app"><img src="assets/nav/portfolio.svg" height="34" alt="Portfolio (external)" /></a>
  <a href="#lets-connect"><img src="assets/nav/connect.svg" height="34" alt="Let's connect" /></a>
</p>

<p align="center"><sub><a href="https://www.linkedin.com/in/sarishrchavan">LinkedIn</a> · <a href="https://sarishchavan.vercel.app">Portfolio</a> · <a href="https://heliox-ai.vercel.app">Heliox AI ↗</a> · <a href="https://agentreadyai.app">AgentReady ↗</a></sub></p>

<a href="docs/profile-audit.md#verified-numbers"><img src="assets/snapshot/snapshot.svg" width="100%" alt="2 live products (Heliox AI, AgentReady) · 5 flagship builds · 1,400+ automated tests across Heliox, DarwinUX and Engram · end-to-end 0→1 ownership. Click for how each number is counted." /></a>

I like the part of a product nobody has figured out yet. I take an idea from a blank repo to something people can use: the data model, the API, the interface, the AI that earns its place, and the tests and infrastructure that keep it honest. Lately that means GPU cost intelligence, AI search visibility, and agents that improve software without being trusted blindly.

## Products

<a href="https://heliox-ai.vercel.app"><img src="assets/products/heliox-card.jpg" width="100%" alt="Heliox AI — GPU cost intelligence for ML teams. Screenshot of the live dashboard in public demo mode with sample data." /></a>

**Heliox AI** tells ML teams which model, team and job is spending their GPU budget, and how much of it sat idle. A Kubernetes agent measures busy vs. allocated GPU-hours, and AWS, GCP and Azure bills feed one attribution engine. Every major metric can show its own formula, inputs and confidence.

<sub>[Live product](https://heliox-ai.vercel.app) · [Source](https://github.com/Sarishc/Heliox-AI) · [Architecture](https://github.com/Sarishc/Heliox-AI/blob/main/ARCHITECTURE.md) · ~800 tests · Terraform · Helm</sub>

<a href="https://agentreadyai.app"><img src="assets/products/agentready-card.jpg" width="100%" alt="AgentReady — how AI assistants see, cite and rank your brand. Screenshot of the public homepage at agentreadyai.app." /></a>

**AgentReady** shows companies how ChatGPT, Claude, Gemini, Perplexity and Grok describe them, and what to change. It's a multi-tenant SaaS with durable scan orchestration. A scan across five engines can finish as *partial* with useful results instead of failing whole. Stripe billing, Clerk orgs, and a 60-model Prisma schema.

<sub>[Live product](https://agentreadyai.app) · Source is private, architecture walkthrough on request</sub>

<a href="https://github.com/Sarishc/darwin-ux"><img src="assets/products/darwinux.svg" width="100%" alt="DarwinUX — software that learns how to redesign itself. Architecture illustration, not a screenshot." /></a>

**DarwinUX** turns user telemetry into evidence, researches UX fixes with a bounded LangGraph graph, and tests candidate UI changes in a sandbox and a controlled experiment. The AI never edits source code and never ships without human approval.

<sub>[Source](https://github.com/Sarishc/darwin-ux) · [Agent architecture](https://github.com/Sarishc/darwin-ux/blob/main/docs/AGENT_ARCHITECTURE.md) · [Evaluation strategy](https://github.com/Sarishc/darwin-ux/blob/main/docs/EVALUATION_STRATEGY.md) · ~530 tests</sub>

<details>
<summary><b>Two more products</b>: Engram (open source) · Versionwell (in development)</summary>
<br />

<a href="https://github.com/Sarishc/Engram-A-Universal-Memory-Layer-for-LLMs"><img src="assets/products/engram.svg" width="100%" alt="Engram — a provider-agnostic memory layer for LLM apps. Architecture illustration." /></a>

**Engram** is a memory layer any LLM app can share. It ingests text, PDFs, images, video and chat exports, retrieves with hybrid search, and builds a knowledge graph. Swapping OpenAI, Anthropic, Gemini or a local model, or Chroma for Pinecone, is configuration, not a rewrite.

<sub>[Source](https://github.com/Sarishc/Engram-A-Universal-Memory-Layer-for-LLMs) · [Architecture](https://github.com/Sarishc/Engram-A-Universal-Memory-Layer-for-LLMs/blob/main/docs/architecture.md) · ~160 tests</sub>

<img src="assets/products/versionwell.svg" width="100%" alt="Versionwell — evidence-backed migrations when APIs change. Architecture illustration of a product in development." />

**Versionwell** (early, private) diffs OpenAPI specs to find breaking changes, maps them to the code that uses them, and proposes patches. The patches are validated in ephemeral sandboxes before anyone reviews them. Customer code is treated as untrusted throughout.

</details>

<details>
<summary><b>Earlier builds</b>: ContextOS · DeltaIQ · Forge AI · NOVA · Trackwise · Video Lakehouse</summary>
<br />

| Project | What it is | Stack |
| :-- | :-- | :-- |
| [ContextOS](https://github.com/Sarishc/ContextOS) | AI layer over internal knowledge with traceable actions | FastAPI · React · FAISS · Gemini |
| [DeltaIQ](https://github.com/Sarishc/DeltaIQ) | Document change intelligence and impact alerts | FastAPI · PostgreSQL · TypeScript |
| [Forge AI](https://github.com/Sarishc/Forge-AI) | Agentic pipeline orchestration over data stacks | TypeScript · Temporal · BullMQ |
| [NOVA Voice AI](https://github.com/Sarishc/NOVA-Voice-AI) | Voice assistant with calendar and email actions | Python · Whisper · OpenAI |
| [Trackwise](https://github.com/Sarishc/Trackwise) | Documents to trackable cases and evidence | Next.js · FastAPI · MinIO |
| [Video Lakehouse](https://github.com/Sarishc/Real-Time-Video-Streaming-Analytics-Lakehouse) | Streaming analytics reference pipeline | Kafka · Spark · Delta Lake |

</details>

## AI engineering

<img src="assets/capabilities/capability-map.svg" width="100%" alt="Capability map. AI applications: multi-provider LLMs, structured outputs, AI-native SaaS, multimodal ingestion, voice AI. Agentic systems: LangGraph orchestration, human-in-the-loop gates, durable run state, stale-run recovery, guardrails. Retrieval and memory: RAG, vector stores, hybrid search, embeddings, knowledge graphs. AI reliability: golden-set evals, prompt versioning, typed provider failures, OpenTelemetry tracing, sandboxed validation. Each is tagged with the projects that implement it." />

<sub>Evidence: [golden-set evals](https://github.com/Sarishc/darwin-ux/blob/main/docs/EVALUATION_STRATEGY.md) · [mutation safety rules](https://github.com/Sarishc/darwin-ux/blob/main/docs/MUTATION_SAFETY.md) · [RAG design](https://github.com/Sarishc/darwin-ux/blob/main/docs/RAG_ARCHITECTURE.md) · [LLM tracing](https://github.com/Sarishc/darwin-ux/blob/main/docs/OBSERVABILITY.md) · [hybrid retrieval](https://github.com/Sarishc/Engram-A-Universal-Memory-Layer-for-LLMs/blob/main/engram/core/retrieval.py) · [Whisper voice](https://github.com/Sarishc/NOVA-Voice-AI) · [FAISS + Gemini](https://github.com/Sarishc/ContextOS)</sub>

## Architecture

<img src="assets/architecture/darwinux-loop.svg" width="100%" alt="DarwinUX evolution loop: telemetry, signals, product memory, LangGraph research graph, decision gate, candidate spec, sandbox evaluation, experiment, human approval, next generation or rollback." />

<details>
<summary><b>DarwinUX: trade-offs and failure handling</b></summary>
<br />

- **Bounded graph over a free agent.** A fixed LangGraph topology with a decision gate (proceed · review · reject). It's less "autonomous", but every run is explainable and testable.
- **Specs, not code.** The AI proposes a schema-validated UI spec rendered from an allowlist. It cannot touch source, auth, secrets, infra or CI.
- **Durable by default.** Work moves through a PostgreSQL-backed queue with leases. An expired lease is retried, and repeated failures land in a dead-letter queue instead of vanishing.
- **Every stage is evaluated.** Golden sets cover retrieval, hypotheses, decisions, mutations and sandbox output, and runs are traced with OpenTelemetry.
- **Reversible.** Experiments get a bounded traffic share. Promotion needs a human, and rollback restores the previous generation.

</details>

<details>
<summary><b>Heliox AI: system architecture</b></summary>
<br />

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
  API -.-> INFRA["Terraform → ECS Fargate · RDS · ElastiCache"]
```

- **Unmeasured beats guessed.** Spend without agent data is reported as *unmeasured*, never estimated silently.
- **One engine, many surfaces.** The dashboard, reports, forecasts and alerts all read the same attribution engine, so numbers can't drift apart.
- **Releases are gated.** Production and artifact releases need explicit approval, and security scans block the pipeline.

</details>

### How I build

<img src="assets/architecture/lifecycle.svg" width="100%" alt="Zero-to-one lifecycle with real examples: Discover (AgentReady), Define (Heliox AI), Architect (DarwinUX), Build (AgentReady), Evaluate (DarwinUX), Deploy (Heliox AI), Iterate (DarwinUX)." />

**Products, not features.** Start from the user's problem and the smallest system that solves it end to end.<br />
**Accountable AI.** Bound it, evaluate it, trace it, and keep a human at the gates that matter.<br />
**Design for failure.** Explicit states and an honest "unknown" beat silent success.

## Stack

<img src="assets/skills/stack.svg" width="100%" alt="Languages: Python, TypeScript, JavaScript, SQL. AI and ML: OpenAI, Anthropic, Gemini, LangGraph, LangChain, Whisper. Frontend: Next.js, React, Tailwind CSS, tRPC. Backend: FastAPI, Node.js, SQLAlchemy, Temporal. Data and storage: PostgreSQL, pgvector, Redis, Prisma. Cloud and infra: AWS, Docker, Kubernetes, Terraform, Vercel. Data engineering: Kafka, Spark, Delta Lake. Quality and observability: pytest, Playwright, GitHub Actions, OpenTelemetry." />

## Activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/activity/shipping-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/activity/shipping-light.svg" />
  <img src="assets/activity/shipping-dark.svg" width="100%" alt="Recently shipped: the latest feature and fix commits across public repositories, refreshed daily by a GitHub Action." />
</picture>

<details>
<summary><b>Language mix and contribution graph</b></summary>
<br />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/activity/languages-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/activity/languages-light.svg" />
  <img src="assets/activity/languages-dark.svg" width="100%" alt="Language mix across public repositories pushed in the last 12 months." />
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Sarishc/SarishC/output/snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Sarishc/SarishC/output/snake-light.svg" />
  <img src="https://raw.githubusercontent.com/Sarishc/SarishC/output/snake-dark.svg" width="100%" alt="Contribution graph animation" />
</picture>

<sub>Generated in this repo from public data only; the profile repo's own commits are excluded. Method: [docs/maintenance.md](docs/maintenance.md).</sub>

</details>

## Let's connect

<a href="https://www.linkedin.com/in/sarishrchavan"><img src="assets/footer/cta.svg" width="100%" alt="Have something ambitious to build? I work with founders and engineering teams to take AI products from idea to production. Opens LinkedIn." /></a>

<p align="center"><a href="https://www.linkedin.com/in/sarishrchavan"><b>LinkedIn</b></a> · <a href="https://sarishchavan.vercel.app"><b>Portfolio</b></a> · <a href="https://heliox-ai.vercel.app">Heliox AI</a> · <a href="https://agentreadyai.app">AgentReady</a></p>

<p align="center"><sub>Every visual is generated by <a href="scripts">scripts</a> in this repo · numbers are <a href="docs/profile-audit.md#verified-numbers">reproducible</a> · <a href="docs/maintenance.md">maintenance</a> · <a href="#top">back to top ↑</a></sub></p>
