# Atlas Program Plan

This document is the planning baseline for Atlas. It consolidates the product spec, UI/UX direction, backend architecture, database architecture, investigation engine, API provider layer, and technology stack into a single execution plan.

It is intentionally non-implementation. No feature code, placeholder code, or scaffolding is defined here beyond target structure and dependency planning.

## 1. Complete Project Architecture

### Product Intent

Atlas is an enterprise website intelligence and OSINT investigation platform. Its job is to accept a target such as a domain, URL, IP, email, ASN, or hash, collect evidence from live sources, normalize it, correlate it, score risk, and present the results in a case-centric analyst workspace.

### Primary System Boundaries

- Web app for analysts, investigators, admins, and executives
- API backend for orchestration, auth, search, evidence, and provider adapters
- Investigation engine for concurrent collection and correlation
- Provider adapter layer for live intelligence sources
- Persistent storage for cases, investigations, evidence, audit logs, settings, and org data
- Graph and search subsystems for relationships and retrieval
- Queue/worker subsystem for asynchronous collection and enrichment

### Architectural Style

- REST-first application architecture
- Thin route handlers, typed service layer, repository layer beneath that
- Plugin-based collector model for intelligence gathering
- Adapter-based provider model for third-party integrations
- Eventful but auditable mutation flow
- Multi-tenant, organization-scoped data model

### Target Runtime Topology

- Next.js frontend
- FastAPI backend
- Redis for cache and task queue
- Celery workers for long-running collection jobs
- Supabase PostgreSQL for primary relational storage
- Neo4j for entity relationship graph
- OpenSearch for text and entity search

## 2. Planned Folder Structure

This is the target structure for the program, not a created folder tree.

```text
Atlas/
├── apps/
│   ├── web/
│   │   ├── src/
│   │   │   ├── app/
│   │   │   ├── components/
│   │   │   ├── features/
│   │   │   ├── lib/
│   │   │   ├── services/
│   │   │   ├── stores/
│   │   │   ├── types/
│   │   │   └── styles/
│   │   └── public/
│   └── api/
│       └── atlas/
│           ├── api/
│           │   └── routes/
│           ├── core/
│           ├── middleware/
│           ├── services/
│           ├── repositories/
│           ├── modules/
│           │   ├── collectors/
│           │   └── intelligence/
│           ├── integrations/
│           ├── graph/
│           ├── search/
│           ├── risk/
│           ├── timeline/
│           ├── reports/
│           ├── monitoring/
│           ├── notifications/
│           ├── audit/
│           └── workers/
├── packages/
│   ├── database/
│   │   └── prisma/
│   └── shared/
└── docs/
```

## 3. Dependency Tree

### Runtime Dependencies

```text
Browser
└── Next.js Web App
    ├── Auth/session client
    ├── UI design system
    ├── React Query
    ├── Zustand
    └── API client
        └── FastAPI Backend
            ├── Auth and RBAC middleware
            ├── Route controllers
            ├── Service layer
            ├── Repository layer
            ├── Investigation engine
            ├── Provider adapters
            ├── Collector plugins
            ├── Search/index services
            ├── Graph services
            ├── Queue/workers
            └── Audit/logging
                ├── PostgreSQL via Supabase
                ├── Redis
                ├── Neo4j
                └── OpenSearch
```

### Build-Time Dependencies

```text
Root workspace
├── web workspace
│   ├── Next.js
│   ├── TypeScript
│   ├── Tailwind CSS
│   └── ESLint/Prettier
├── api workspace
│   ├── FastAPI
│   ├── Pydantic
│   ├── SQLAlchemy/Alembic
│   ├── Celery
│   └── test tooling
└── database package
    ├── Prisma client generation
    └── schema/migration tooling
```

## 4. System Architecture Diagram

```mermaid
flowchart LR
  U[Analyst / Admin / Executive] --> W[Next.js Web App]
  W -->|Bearer JWT| A[FastAPI API]

  A --> R[Route Layer]
  R --> S[Service Layer]
  S --> I[Investigation Engine]
  S --> P[Provider Adapters]
  S --> G[Graph Service]
  S --> X[Search Service]
  S --> T[Timeline / Reporting / Monitoring]

  I --> C[Collector Plugins]
  C --> Q[Celery Queue]
  Q --> K[Redis]
  C --> E[Evidence Store]

  A --> DB[(Supabase PostgreSQL)]
  A --> N[(Neo4j)]
  A --> O[(OpenSearch)]
  A --> Z[(Redis Cache)]

  P --> EX[External Providers]
  C --> EX

  A --> AU[Audit Log]
  AU --> DB
```

## 5. Module Dependency Graph

```mermaid
flowchart TB
  web[apps/web]
  api[apps/api]
  db[packages/database]
  shared[packages/shared]

  web --> shared
  web --> api

  api --> shared
  api --> db

  api --> core[core]
  api --> auth[auth/settings]
  api --> routes[api/routes]
  api --> svc[services]
  api --> repo[repositories]
  api --> collect[modules/collectors]
  api --> intel[modules/intelligence]
  api --> integ[integrations]
  api --> graph[graph]
  api --> search[search]
  api --> timeline[timeline]
  api --> report[reports]
  api --> monitor[monitoring]
  api --> notif[notifications]
  api --> audit[audit]
  api --> workers[workers]

  routes --> svc
  svc --> repo
  svc --> collect
  svc --> intel
  svc --> graph
  svc --> search
  svc --> audit
  svc --> notif
  workers --> collect
  workers --> intel
  collect --> integ
```

## 6. Feature Implementation Roadmap

### Phase 0: Discovery and Planning

- Confirm product scope and success criteria
- Freeze design system direction
- Validate data model and external provider availability
- Confirm tenancy model and RBAC matrix

### Phase 1: Folder Structure

- Create the target repository tree
- Separate app, package, backend, and docs layers
- Prepare module boundaries before code placement

### Phase 2: Project Setup

- Configure Next.js, FastAPI, Supabase, Redis, Neo4j, OpenSearch, Docker, GitHub Actions, ESLint, Prettier, Husky
- Establish workspace scripts and environment loading
- Create baseline CI/CD and local developer workflow

### Phase 3: Design System

- Build reusable UI primitives and layout shells
- Define typography, spacing, motion, themes, icons, tables, dialogs, forms, and chart patterns

### Phase 4: Authentication and Tenant Control

- Implement Supabase Auth, OAuth, JWT, MFA, organizations, and RBAC

### Phase 5: Database and Storage Layer

- Create Prisma schema and migrations
- Add indexes, relationships, storage policies, and RLS rules

### Phase 6: Provider Adapter Layer

- Implement adapters for each external API/provider
- Standardize retry, normalization, caching, quota, and health handling

### Phase 7: Plugin Framework

- Build collector interfaces, manifests, registry, and execution contracts
- Do not implement domain-specific plugins yet

### Phase 8: Investigation Engine

- Add queue orchestration, workers, timeline, risk, correlation, and evidence handling

### Phase 9: Plugins

- Add collectors incrementally: WHOIS, DNS, SSL/TLS, subdomains, threat intel, monitoring, and related enrichment

### Phase 10: AI Layer

- Add summaries, risk reasoning, explanations, and recommendations on top of verified data

### Phase 11: Reporting and Operational Features

- Reports, graph, monitoring, notifications, exports

### Phase 12: Testing, CI/CD, Optimization, Deployment

- Complete unit/integration coverage, deployment automation, and runtime hardening

## 7. Database Entity List

Planned core entities, aligned to the current Prisma schema and the product spec:

- Organization
- OrganizationMember
- User identity profile mapping
- Case
- Investigation
- Evidence
- CollectorRun
- AuditLog
- Settings / workspace configuration
- Notification
- Report
- MonitoringRule
- ProviderConfig
- ProviderUsageRecord
- GraphNode
- GraphEdge
- TimelineEvent
- ExportJob
- SearchIndexEntry

### Key Relationships

- Organization owns many cases, investigations, members, logs, and settings
- Case owns many investigations
- Investigation owns many evidence records and collector runs
- Evidence belongs to one investigation
- Audit logs reference actor, organization, resource, and metadata
- Graph and search records are derived from investigations and evidence

## 8. API Provider List

Planned provider adapters for Atlas:

- VirusTotal
- OTX
- AbuseIPDB
- URLHaus
- ThreatFox
- PhishTank
- Safe Browsing
- Hybrid Analysis
- WHOIS / RDAP sources
- DNS resolvers / passive DNS sources
- Certificate transparency source(s)
- HTTP fetch and TLS inspection
- Shodan
- Censys
- SecurityTrails
- OpenAI-compatible AI provider
- Supabase Auth
- Redis
- Neo4j
- OpenSearch

Each provider adapter should expose:

- Health check
- Quota / usage
- Retry policy
- Cache policy
- Error normalization
- Response normalization

## 9. Environment Variables List

### Web

- `NEXT_PUBLIC_API_URL`
- `NEXT_PUBLIC_SUPABASE_URL`
- `NEXT_PUBLIC_SUPABASE_ANON_KEY`

### API

- `APP_NAME`
- `APP_VERSION`
- `DEBUG`
- `API_SECRET_KEY`
- `CORS_ORIGINS`
- `DATABASE_URL`
- `DIRECT_URL`
- `SUPABASE_URL`
- `SUPABASE_SERVICE_ROLE_KEY`
- `SUPABASE_JWT_SECRET`
- `REDIS_URL`
- `CELERY_BROKER_URL`
- `CELERY_RESULT_BACKEND`
- `NEO4J_URI`
- `NEO4J_USER`
- `NEO4J_PASSWORD`
- `OPENSEARCH_URL`
- `SHODAN_API_KEY`
- `CENSYS_API_ID`
- `CENSYS_API_SECRET`
- `VIRUSTOTAL_API_KEY`
- `SECURITYTRAILS_API_KEY`
- `GOOGLE_OAUTH_CLIENT_ID`
- `GOOGLE_OAUTH_CLIENT_SECRET`
- `GITHUB_OAUTH_CLIENT_ID`
- `GITHUB_OAUTH_CLIENT_SECRET`

### Infrastructure / Ops

- `DOCKER_REGISTRY`
- `GITHUB_TOKEN`
- `SENTRY_DSN` if used later
- `RATE_LIMIT_REDIS_URL` if separated from queue/cache

## 10. Security Checklist

- Enforce Bearer JWT on protected endpoints
- Enforce RBAC for every mutation and sensitive read
- Scope every request to organization/workspace context
- Validate all input with typed request models
- Return standardized error envelopes
- Audit all state-changing operations
- Add rate limiting to auth, search, provider, and export routes
- Cache only safe, non-sensitive lookups
- Store secrets only in environment variables or secret managers
- Avoid logging raw tokens, secrets, or sensitive evidence blobs
- Encrypt sensitive storage where applicable
- Use least-privilege API keys per provider
- Apply RLS to Supabase/PostgreSQL tables
- Sign and verify webhooks if any are added
- Sanitize exports and ensure evidence integrity
- Hash and verify evidence artifacts
- Timebox external requests and retries
- Guard against SSRF in all target-based collectors
- Restrict outbound HTTP/TLS probes to allowed patterns where required

## 11. Development Roadmap

### Immediate

- Finalize architecture baseline
- Confirm folder structure and module boundaries
- Freeze auth, database, and provider strategy

### Short Term

- Set up workspace and tooling
- Establish design system
- Wire auth and tenancy
- Define database schema and RLS

### Medium Term

- Build provider adapters
- Build plugin framework
- Implement investigation engine and queue processing
- Add graph/search/timeline/evidence backends

### Long Term

- Complete all collectors and external providers
- Add AI features on top of verified data
- Add reports, monitoring, notifications, exports
- Harden security, observability, and deployment

### Definition of Done for the Program

- Every public endpoint is typed, documented, and consistent
- Every sensitive action is authenticated, authorized, and audited
- Live data comes from real providers or persisted records only
- No fake analytics, no demo payloads, no placeholder data in production surfaces
- The system is maintainable, modular, testable, and deployable

## Current Repo Reality Check

What already exists in the repo today:

- Next.js frontend workspace
- FastAPI backend workspace
- Shared package and database package
- Core case/investigation/dashboard route surface
- Collector registry and plugin model
- Redis/Celery/Neo4j/OpenSearch/Supabase configuration scaffolding

What still needs deliberate implementation in later phases:

- Real authentication and session management
- Full persistence layer and migrations
- External provider adapters beyond the first live collectors
- Dedicated graph, timeline, notification, export, and audit workflows backed by storage
- Full testing and CI hardening
