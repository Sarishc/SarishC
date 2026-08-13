<div align="center">

# Hi, I'm Sarish Chavan

### Software engineer building backend systems, data platforms, and AI-powered products.

[Featured work](#featured-engineering-projects) · [Architecture](#technical-architecture) · [GitHub](https://github.com/Sarishc)

</div>

I build systems end to end: typed product interfaces, API and service layers, durable data models, asynchronous workflows, and cloud deployment foundations. My repositories focus on AI infrastructure, retrieval and memory systems, data products, and operational concerns such as tenant isolation, observability, security controls, testing, and infrastructure as code.

## What I Build

- **Backend systems** — FastAPI and Node.js services, API contracts, authentication and authorization, background work, caching, relational persistence, migrations, and health instrumentation.
- **AI systems** — retrieval-augmented applications, semantic memory, knowledge graphs, document ingestion, provider integrations, and grounded conversational interfaces.
- **Data platforms** — event ingestion, transformation pipelines, data quality workflows, lineage-aware processing, and analytical storage patterns.
- **Cloud infrastructure** — containerized services, Kubernetes workloads, Terraform modules, CI/CD workflows, environment configuration, and production-oriented observability.

## Featured Engineering Projects

### [Heliox AI](https://github.com/Sarishc/Heliox-AI)

GPU cost visibility and optimization platform for ML teams working across AWS, GCP, and Azure. The system combines a FastAPI service layer, PostgreSQL and Redis, a Next.js interface, a Kubernetes usage agent, provider cost integrations, and modular Terraform for AWS deployment.

**Engineering:** multi-tenant APIs · RBAC · rate limiting · cost attribution · forecasting · Kubernetes · Terraform · automated tests

[Architecture](https://github.com/Sarishc/Heliox-AI/blob/main/ARCHITECTURE.md) · [Deployment guide](https://github.com/Sarishc/Heliox-AI/blob/main/DEPLOYMENT_GUIDE.md)

### [Engram](https://github.com/Sarishc/Engram-A-Universal-Memory-Layer-for-LLMs)

Provider-agnostic semantic memory service for AI applications, built around multimodal ingestion, hybrid retrieval, knowledge-graph exploration, and memory-grounded chat. Its architecture separates API, processing, storage, vector retrieval, graph, and connector concerns while scoping operations by tenant and user.

**Engineering:** FastAPI · PostgreSQL · vector storage · Redis/RQ · multimodal ingestion · scoped API keys · Docker · CI

[Architecture](https://github.com/Sarishc/Engram-A-Universal-Memory-Layer-for-LLMs/blob/main/docs/architecture.md) · [API reference](https://github.com/Sarishc/Engram-A-Universal-Memory-Layer-for-LLMs/blob/main/docs/api_reference.md)

### [DeltaIQ](https://github.com/Sarishc/DeltaIQ)

Change-intelligence platform that versions documents, computes structured differences, classifies impact, identifies affected audiences, and emits actionable webhook or Slack-ready output. The implementation uses a FastAPI domain and service layer, PostgreSQL/JSONB with Alembic migrations, and a typed web interface.

**Engineering:** document versioning · rule-based analysis · service boundaries · webhooks · PostgreSQL · Alembic · FastAPI · TypeScript

[Backend guide](https://github.com/Sarishc/DeltaIQ/blob/main/backend/README.md) · [Tests](https://github.com/Sarishc/DeltaIQ/tree/main/backend/app/tests)

### [ContextOS](https://github.com/Sarishc/ContextOS)

AI operating layer for querying internal knowledge and executing traceable actions. The repository combines a React interface with a cleanly layered FastAPI backend, asynchronous PostgreSQL access, Redis caching, Celery workers, retrieval pipelines, metrics, and liveness/readiness endpoints.

**Engineering:** clean architecture · async APIs · background tasks · RAG · caching · metrics · Docker Compose · database migrations

[Backend architecture](https://github.com/Sarishc/ContextOS/blob/main/backend/ARCHITECTURE.md) · [Observability](https://github.com/Sarishc/ContextOS/blob/main/backend/OBSERVABILITY.md)

### [Trackwise](https://github.com/Sarishc/Trackwise)

Full-stack workflow application that turns personal documents and operational inputs into trackable cases and actions. It is organized as a monorepo with a Next.js product surface, FastAPI API, shared types, PostgreSQL migrations, Redis caching, and S3-compatible object storage.

**Engineering:** monorepo design · typed frontend · API boundaries · PostgreSQL · Redis · MinIO · OAuth integration · integration tests

[Project structure](https://github.com/Sarishc/Trackwise/blob/main/PROJECT_STRUCTURE.md) · [Quick start](https://github.com/Sarishc/Trackwise/blob/main/QUICKSTART.md)

## Technical Architecture

| Domain | Evidence-backed toolkit |
| --- | --- |
| **Backend** | Python · FastAPI · Node.js · REST APIs · SQLAlchemy · Pydantic · background workers |
| **Data** | SQL · PostgreSQL · Redis · Kafka · Spark · Delta Lake · ETL/ELT · data modeling |
| **AI** | RAG · agents · semantic memory · vector retrieval · knowledge graphs · tool integrations |
| **Infrastructure** | AWS · Docker · Kubernetes · Terraform · GitHub Actions · health checks · metrics |
| **Frontend** | TypeScript · React · Next.js · Vite · typed API clients |

## How I Engineer

- Treat APIs, schemas, and migrations as long-lived contracts.
- Design failure handling, health checks, and observability with the primary workflow.
- Keep service boundaries explicit and add complexity only where the system requires it.
- Automate repeatable setup, validation, and deployment work.

## Open Source & GitHub

My public work spans production-oriented AI applications, data engineering systems, backend services, cloud infrastructure, and analytical projects. Repository work includes automated tests, CI workflows, architecture notes, deployment guides, API examples, and review-driven pull requests.

[View repositories](https://github.com/Sarishc?tab=repositories) · [View achievements](https://github.com/Sarishc?tab=achievements)

## Currently Building

- **[Heliox AI](https://github.com/Sarishc/Heliox-AI)** — improving the infrastructure, security controls, cost intelligence, and operational path for a multi-cloud GPU optimization platform.
- **[DeltaIQ](https://github.com/Sarishc/DeltaIQ)** — developing document change intelligence that turns versioned content into impact and action signals.

## Connect

[LinkedIn](https://www.linkedin.com/in/sarishrchavan) · [GitHub](https://github.com/Sarishc)

For project-specific questions, use the issue or discussion area in the relevant repository.
