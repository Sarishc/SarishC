<div align="center">

<img src="assets/hero.svg" width="100%" alt="Sarish Chavan — AI Engineer and Full-Stack Product Builder. Building AI-native products from concept to production." />

<br />

[**Products**](#featured-products) · [**AI engineering**](#ai-engineering) · [**Architecture**](#system-architecture) · [**Stack**](#technical-arsenal) · [**Contact**](#connect)

</div>

<br />

## About

I build AI-native products end to end — from the first problem statement to a deployed, observable system. My work sits where product, backend, and AI meet: multi-LLM platforms, agentic workflows with human-in-the-loop gates, retrieval and memory systems, and the infrastructure that keeps them running.

I own the whole lifecycle. On [Heliox AI](https://github.com/Sarishc/Heliox-AI) that meant a Kubernetes GPU agent, a FastAPI cost-attribution engine across three clouds, a Next.js product, Terraform for AWS, and ~750 automated tests behind CI/CD. On [AgentReady](https://agentreadyai.app) it meant a live multi-tenant SaaS that runs the same prompts across several AI engines, with durable scan orchestration, Stripe billing, and a 60-model data schema.

I care about systems that are simple to operate, honest about uncertainty, and measured rather than assumed.

## What I build

| AI-native products | Agentic & retrieval systems | Production foundations |
| :-- | :-- | :-- |
| Multi-LLM SaaS platforms | Bounded LangGraph workflows | FastAPI & Next.js services |
| AI visibility & analytics tools | RAG, hybrid search, knowledge graphs | PostgreSQL, Redis, queues & workers |
| Developer infrastructure | Evaluation harnesses & golden sets | Terraform, Docker, Kubernetes, CI/CD |

<br />

## Featured products

<a href="https://github.com/Sarishc/Heliox-AI"><img src="assets/products/heliox.svg" width="100%" alt="Heliox AI — GPU cost intelligence for ML teams" /></a>

**Problem.** ML teams overspend on GPUs because cloud bills don't say which model, team, or job used the hardware — or how much of it sat idle.<br />
**What I built.** An NVML-based DaemonSet agent that reports busy vs. allocated GPU-hours, cost ingestion from AWS Cost Explorer, GCP BigQuery Billing and Azure Cost Management, and a single attribution engine that powers the dashboard, reports, forecasts, anomaly alerts and recommendations.<br />
**Engineering.** Multi-tenant FastAPI with RBAC, rate limiting and brute-force protection · SQLAlchemy 2 + Alembic · Redis · OpenTelemetry, Prometheus, Sentry · Helm chart · Terraform for ECS Fargate, RDS, ElastiCache and ALB · lint, type-check, test and deploy workflows.<br />
**Differentiator.** Every major metric can return its own formula, inputs, assumptions and confidence (`?include_explain=true`), and spend without agent data is reported as *unmeasured* — not guessed.

[Live product](https://heliox-ai.vercel.app) · [Repository](https://github.com/Sarishc/Heliox-AI) · [Architecture](https://github.com/Sarishc/Heliox-AI/blob/main/ARCHITECTURE.md)

<br />

<a href="https://agentreadyai.app"><img src="assets/products/agentready.svg" width="100%" alt="AgentReady — how AI assistants see, cite, and rank your brand" /></a>

**Problem.** Buyers now ask ChatGPT, Claude, Gemini and Perplexity for recommendations, and most companies can't see whether they're mentioned, how they're described, or what to change.<br />
**What I built.** A full SaaS: visibility audits across AI engines, 0–100 scoring by citation rate, position, sentiment and consistency, competitor and citation-gap analysis, prompt monitoring, A/B content simulation, llms.txt and JSON-LD generation, CMS integration packages, and an agency multi-client view.<br />
**Engineering.** Next.js + TypeScript with tRPC · Prisma over a 60-model schema · Clerk organizations · Stripe billing behind launch gates · durable scan orchestration with explicit state transitions, heartbeats, stale-run recovery, and per-provider failure states (`rate_limited`, `timed_out`, `parse_failed`) · staged rollout via feature flags and org allowlists.<br />
**Differentiator.** Built for partial failure: a scan across five providers can complete as `partial` with useful output instead of failing as a whole.

[Live product](https://agentreadyai.app) · *Source is private — architecture walkthrough available on request.*

<br />

<a href="https://github.com/Sarishc/darwin-ux"><img src="assets/products/darwinux.svg" width="100%" alt="DarwinUX — software that learns how to redesign itself" /></a>

**Problem.** Product teams find UX friction late, and "AI that edits your UI" is unsafe without evidence, evaluation, and a human in control.<br />
**What I built.** A closed loop: browser telemetry → behavioral signals → product memory retrieval → a bounded LangGraph research graph → a decision gate → a candidate UI-spec mutation → sandboxed evaluation → controlled traffic experiment → human approval, promotion and rollback.<br />
**Engineering.** FastAPI with a durable PostgreSQL-backed queue and worker · pgvector product memory · provider-agnostic LLM port with deterministic and traced adapters · Zod-validated, allowlisted UI specs rendered in jsdom for sandbox checks · golden-set evals at every stage · OpenTelemetry run tracing · ~530 backend tests plus Vitest.<br />
**Differentiator.** The AI never edits source code, never ships a change without human approval, and never touches auth, secrets, infrastructure or CI/CD — enforced by design, not convention.

[Repository](https://github.com/Sarishc/darwin-ux) · [Agent architecture](https://github.com/Sarishc/darwin-ux/blob/main/docs/AGENT_ARCHITECTURE.md) · [Evaluation strategy](https://github.com/Sarishc/darwin-ux/blob/main/docs/EVALUATION_STRATEGY.md)

<br />

<a href="https://github.com/Sarishc/Engram-A-Universal-Memory-Layer-for-LLMs"><img src="assets/products/engram.svg" width="100%" alt="Engram — a provider-agnostic memory layer for LLM apps" /></a>

**Problem.** Every LLM app re-implements ingestion, retrieval and memory, usually locked to one model vendor and one vector store.<br />
**What I built.** A memory service that ingests text, PDFs, images, video and chat exports; retrieves with hybrid search; builds a knowledge graph; and answers with memory-grounded chat — plus Slack, Notion and Google Drive connectors and a Python SDK.<br />
**Engineering.** Pluggable providers (OpenAI, Anthropic, Google, local sentence-transformers) and vector stores (Chroma, Pinecone) behind base interfaces · Whisper transcription · Redis/RQ workers · tenant- and user-scoped API keys · Alembic · Docker · CI · ~150 tests.<br />
**Differentiator.** Swapping the model or vector database is configuration, not a rewrite.

[Repository](https://github.com/Sarishc/Engram-A-Universal-Memory-Layer-for-LLMs) · [Architecture](https://github.com/Sarishc/Engram-A-Universal-Memory-Layer-for-LLMs/blob/main/docs/architecture.md)

<br />

<img src="assets/products/versionwell.svg" width="100%" alt="Versionwell — evidence-backed migrations when APIs and SDKs change" />

**Problem.** Breaking changes in APIs and SDKs force developers to find affected code, interpret migration notes, patch, and re-validate — by hand.<br />
**In progress.** GitHub OAuth and a least-privilege GitHub App, OpenAPI ingestion and diffing, breaking-change detection, repository usage scanning, impact planning, and AI-proposed patches that are validated in isolated, ephemeral sandboxes before anyone sees them.<br />
**Differentiator.** Customer code is treated as untrusted and every AI edit is pinned to a revision and backed by evidence. *Early-stage, private.*

<br />

<details>
<summary><b>More things I've built</b></summary>
<br />

| Project | What it is | Stack |
| :-- | :-- | :-- |
| [ContextOS](https://github.com/Sarishc/ContextOS) | AI operating layer for internal knowledge and traceable actions | FastAPI · React · Celery · FAISS · Gemini · Redis |
| [DeltaIQ](https://github.com/Sarishc/DeltaIQ) | Document change intelligence: versioning, impact classification, alerts | FastAPI · PostgreSQL/JSONB · Alembic · TypeScript |
| [Forge AI](https://github.com/Sarishc/Forge-AI) | Agentic service that connects to data stacks and orchestrates pipelines | TypeScript · Temporal · BullMQ · Prisma · FastAPI |
| [NOVA Voice AI](https://github.com/Sarishc/NOVA-Voice-AI) | Voice assistant with speech-to-text, calendar and email actions | Python · Whisper · OpenAI · FastAPI |
| [Trackwise](https://github.com/Sarishc/Trackwise) | Workflow system turning documents into trackable cases and evidence | Next.js · FastAPI · PostgreSQL · MinIO |
| [Video Lakehouse](https://github.com/Sarishc/Real-Time-Video-Streaming-Analytics-Lakehouse) | Streaming analytics reference pipeline | Kafka · Spark · Delta Lake · Snowflake |

</details>

## AI engineering

What I've implemented in code — not just installed.

| Capability | Where it's demonstrated |
| :-- | :-- |
| **Multi-provider LLM integration** | AgentReady (OpenAI, Anthropic and more per configuration) · Engram (OpenAI, Anthropic, Google, local models) |
| **Agentic workflows with guardrails** | DarwinUX — bounded LangGraph graph, decision gates, human approval, rollback |
| **Retrieval & memory** | Engram (hybrid retrieval, knowledge graph, Chroma/Pinecone) · DarwinUX (pgvector) · ContextOS (FAISS) |
| **Structured outputs & validation** | DarwinUX — versioned prompts, Zod-validated UI specs · AgentReady — typed parse failures per provider |
| **LLM evaluation** | DarwinUX — golden-set evals for retrieval, hypotheses, research, decisions, mutations, sandbox, experiments |
| **Reliable AI orchestration** | AgentReady — durable scan state machine, heartbeats, retries, partial completion |
| **AI observability** | DarwinUX — traced LLM port and OpenTelemetry run tracing · Heliox — OpenTelemetry, Prometheus |
| **Speech & multimodal** | NOVA (Whisper speech-to-text) · Engram (PDF, image, video ingestion) |
| **AI safety by design** | DarwinUX mutation safety rules · Versionwell untrusted-code sandboxing |

## System architecture

<details open>
<summary><b>Heliox AI</b> — multi-cloud GPU cost intelligence</summary>
<br />

```mermaid
flowchart LR
  subgraph Clusters["Customer GPU clusters"]
    A["DaemonSet agent<br/>NVML utilization"]
  end
  subgraph Clouds["Cloud billing"]
    AWS["AWS Cost Explorer"]
    GCP["GCP BigQuery Billing"]
    AZ["Azure Cost Mgmt"]
  end
  UI["Next.js app"] --> API
  A -->|usage snapshots| API
  AWS & GCP & AZ -->|cost snapshots| API
  subgraph Core["FastAPI service"]
    API["API · auth · RBAC<br/>rate limiting"]
    ATTR["Attribution engine<br/>idle waste · cost per model"]
    SVC["Forecasting · anomalies<br/>reports · recommendations"]
  end
  API --> ATTR --> SVC
  API --- PG[("PostgreSQL")]
  API --- RD[("Redis")]
  SVC -->|alerts| SL["Slack · email"]
  Core -.-> OBS["OpenTelemetry · Prometheus · Sentry"]
  Core -.->|Terraform| INFRA["AWS ECS Fargate · RDS · ElastiCache · ALB"]
```

</details>

<details>
<summary><b>DarwinUX</b> — evidence-driven, human-gated UI evolution</summary>
<br />

```mermaid
flowchart TD
  U["Users on Generation N UI"] -->|telemetry SDK| ING["FastAPI ingest"]
  ING --> Q[("PostgreSQL durable queue")] --> W["Worker → behavioral signals"]
  W --> MEM["Product memory<br/>pgvector retrieval"]
  MEM --> G["LangGraph research graph<br/>hypothesis · evidence"]
  G --> D{"Decision gate<br/>proceed · review · reject"}
  D -->|proceed| M["Candidate UI-spec mutation"]
  M --> S["Sandbox: Zod schema · jsdom render · evals"]
  S --> E["Controlled experiment<br/>bounded traffic share"]
  E --> H{"Human approval"}
  H -->|promote| N["Generation N+1"]
  H -->|reject / rollback| U
  N --> U
  G -.-> O["OpenTelemetry traces"]
```

</details>

## Zero-to-one product engineering

<img src="assets/lifecycle.svg" width="100%" alt="Idea, strategy, system design, engineering, AI integration, testing, deployment, iteration" />

I take products from a blank repository to production as a single owner: framing the problem, choosing scope, designing the data model and API contracts, building the frontend and backend, integrating AI where it earns its place, writing the tests and CI, provisioning infrastructure, and iterating from telemetry.

## Technical arsenal

| Area | Tools I've shipped with |
| :-- | :-- |
| **Languages** | Python · TypeScript · JavaScript · SQL |
| **AI & ML** | OpenAI · Anthropic · Gemini · LangGraph · LangChain · sentence-transformers · Whisper · pgvector · Chroma · Pinecone · FAISS |
| **Frontend** | Next.js · React · Tailwind CSS · tRPC · Zod |
| **Backend** | FastAPI · Node.js · SQLAlchemy · Pydantic · Celery · RQ · BullMQ · Temporal |
| **Data & storage** | PostgreSQL · Redis · Prisma · Alembic · Supabase · Kafka · Spark · Delta Lake · Snowflake |
| **Cloud & infra** | AWS (ECS Fargate, RDS, ElastiCache) · Terraform · Docker · Kubernetes · Helm · Vercel |
| **Quality & ops** | GitHub Actions · pytest · Vitest · Playwright · OpenTelemetry · Prometheus · Sentry · Stripe · Clerk |

## Engineering activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Sarishc/SarishC/output/snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Sarishc/SarishC/output/snake-light.svg" />
  <img alt="Contribution graph animation" src="https://raw.githubusercontent.com/Sarishc/SarishC/output/snake-dark.svg" width="100%" />
</picture>

## How I build

- **Products, not features.** Start from the user's problem and the smallest system that solves it end to end.
- **Make AI accountable.** Bound it, evaluate it with golden sets, trace it, and keep a human at the gates that matter.
- **Design for partial failure.** Explicit states, retries and honest "unknown" beat silent success.
- **Contracts outlive code.** Treat schemas, migrations and APIs as long-lived commitments.
- **Simple to operate.** Add complexity only where the system proves it needs it.

## Connect

I'm interested in **AI engineering, founding engineer, forward-deployed, and full-stack AI product roles** at teams building real AI products. If you're working on something ambitious, I'd like to hear about it.

[LinkedIn](https://www.linkedin.com/in/sarishrchavan) · [Portfolio](https://sarishchavan.vercel.app) · [Heliox AI](https://heliox-ai.vercel.app) · [AgentReady](https://agentreadyai.app)

<sub>Visuals are generated from <code>scripts/build_assets.py</code> and the activity graph is rebuilt daily by a GitHub Action — see <a href="MAINTAINING.md">MAINTAINING.md</a>.</sub>
