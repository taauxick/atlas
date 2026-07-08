# Atlas Implementation Roadmap

This roadmap is derived from the audit report and optimized for production readiness, not feature count.

No implementation is included here.

## Milestone 1: Critical

### Goal
Establish the minimum production-safe foundation: durable persistence, real authentication, enforced authorization, organization scoping, and basic operational correctness.

### Why It Matters

- Without this milestone, Atlas remains a scaffold with shared in-memory state and dev-only identity assumptions.
- Production deployment is unsafe until identity, tenancy, persistence, and authorization are real.
- Every other feature depends on trusted data access and stable session handling.

### Dependencies

- Supabase Auth / JWT configuration
- Supabase PostgreSQL connectivity
- Database migrations and schema ownership
- Organization and member model source of truth
- Route-level request context enforcement
- RBAC policy design

### Files Affected

- [apps/api/atlas/security/auth.py](../apps/api/atlas/security/auth.py)
- [apps/api/atlas/api/routes/auth.py](../apps/api/atlas/api/routes/auth.py)
- [apps/api/atlas/api/dependencies.py](../apps/api/atlas/api/dependencies.py)
- [apps/api/atlas/api/routes/organizations.py](../apps/api/atlas/api/routes/organizations.py)
- [apps/api/atlas/api/routes/users.py](../apps/api/atlas/api/routes/users.py)
- [apps/api/atlas/services/store.py](../apps/api/atlas/services/store.py)
- [apps/api/atlas/services/cases.py](../apps/api/atlas/services/cases.py)
- [apps/api/atlas/services/investigations.py](../apps/api/atlas/services/investigations.py)
- [apps/api/atlas/repositories/base.py](../apps/api/atlas/repositories/base.py)
- [apps/api/atlas/repositories/cases.py](../apps/api/atlas/repositories/cases.py)
- [apps/api/atlas/repositories/investigations.py](../apps/api/atlas/repositories/investigations.py)
- [apps/api/atlas/database/session.py](../apps/api/atlas/database/session.py)
- [packages/database/prisma/schema.prisma](../packages/database/prisma/schema.prisma)

### Estimated Complexity

High to very high.

### Estimated Implementation Order

1. Replace dev-token authentication fallback with JWT-backed identity verification.
2. Define the persisted organization/member/session source of truth.
3. Replace in-memory case and investigation storage with repository-backed persistence.
4. Enforce organization scoping and RBAC in route and service layers.
5. Add migration-backed schema support for the core domain entities.
6. Wire audit emission to all sensitive mutations.

## Milestone 2: High

### Goal
Make the platform operationally durable: provider adapters, queue reliability, background processing, audit trails, monitoring, validation, and error handling.

### Why It Matters

- Atlas needs reliable enrichment and investigation execution to be useful at enterprise scale.
- Provider failures, queue instability, and inconsistent error behavior will quickly surface in production.
- This milestone turns the system from a secure core into an actually usable platform.

### Dependencies

- Milestone 1 persistence and authentication
- Redis and Celery reliability
- Standardized request/response validation
- Audit log persistence
- Provider credential management

### Files Affected

- [apps/api/atlas/workers/tasks.py](../apps/api/atlas/workers/tasks.py)
- [apps/api/atlas/workers/jobs/collectors.py](../apps/api/atlas/workers/jobs/collectors.py)
- [apps/api/atlas/workers/jobs/pipeline.py](../apps/api/atlas/workers/jobs/pipeline.py)
- [apps/api/atlas/services/investigation_engine.py](../apps/api/atlas/services/investigation_engine.py)
- [apps/api/atlas/modules/intelligence/services/pipeline.py](../apps/api/atlas/modules/intelligence/services/pipeline.py)
- [apps/api/atlas/modules/collectors/registry.py](../apps/api/atlas/modules/collectors/registry.py)
- [apps/api/atlas/modules/collectors/plugins/whois/collector.py](../apps/api/atlas/modules/collectors/plugins/whois/collector.py)
- [apps/api/atlas/modules/collectors/plugins/dns/collector.py](../apps/api/atlas/modules/collectors/plugins/dns/collector.py)
- [apps/api/atlas/modules/collectors/plugins/http/collector.py](../apps/api/atlas/modules/collectors/plugins/http/collector.py)
- [apps/api/atlas/modules/collectors/plugins/threatintel/collector.py](../apps/api/atlas/modules/collectors/plugins/threatintel/collector.py)
- [apps/api/atlas/core/cache.py](../apps/api/atlas/core/cache.py)
- [apps/api/atlas/middleware/rate_limit.py](../apps/api/atlas/middleware/rate_limit.py)
- [apps/api/atlas/core/exceptions.py](../apps/api/atlas/core/exceptions.py)
- [apps/api/atlas/api/routes/providers.py](../apps/api/atlas/api/routes/providers.py)
- [apps/api/atlas/api/routes/monitoring.py](../apps/api/atlas/api/routes/monitoring.py)
- [apps/api/atlas/api/routes/audit.py](../apps/api/atlas/api/routes/audit.py)
- [apps/api/atlas/api/routes/reports.py](../apps/api/atlas/api/routes/reports.py)
- [apps/api/atlas/api/routes/export.py](../apps/api/atlas/api/routes/export.py)

### Estimated Complexity

High.

### Estimated Implementation Order

1. Persist audit logs and job/run state.
2. Standardize validation and error envelopes across the API.
3. Implement durable Celery job tracking, retries, and failure handling.
4. Convert provider health/quota/usage endpoints into real adapters.
5. Connect collectors to reliable provider data and normalized evidence.
6. Make monitoring, reports, exports, and audit routes backed by persisted records.
7. Expand cache policy and rate limiting beyond the current defaults.

## Milestone 3: Medium

### Goal
Strengthen observability, search, graph, timeline, and testing so the platform can be safely operated and maintained.

### Why It Matters

- Production systems need traceability, searchability, and test coverage before feature expansion.
- Without confidence tooling, regressions will become expensive and difficult to isolate.
- This milestone improves operational clarity and developer velocity.

### Dependencies

- Milestone 1 and 2 persistence / reliability foundations
- Graph and search storage targets
- Logging and metrics strategy
- API and worker instrumentation

### Files Affected

- [apps/api/atlas/graph/engine.py](../apps/api/atlas/graph/engine.py)
- [apps/api/atlas/timeline/engine.py](../apps/api/atlas/timeline/engine.py)
- [apps/api/atlas/search/engine.py](../apps/api/atlas/search/engine.py)
- [apps/api/atlas/notifications/engine.py](../apps/api/atlas/notifications/engine.py)
- [apps/api/atlas/risk/engine.py](../apps/api/atlas/risk/engine.py)
- [apps/api/atlas/api/routes/graph.py](../apps/api/atlas/api/routes/graph.py)
- [apps/api/atlas/api/routes/timeline.py](../apps/api/atlas/api/routes/timeline.py)
- [apps/api/atlas/api/routes/search.py](../apps/api/atlas/api/routes/search.py)
- [apps/api/atlas/api/routes/notifications.py](../apps/api/atlas/api/routes/notifications.py)
- [apps/api/atlas/api/routes/dashboard.py](../apps/api/atlas/api/routes/dashboard.py)
- [apps/api/atlas/core/logging.py](../apps/api/atlas/core/logging.py)
- [apps/api/atlas/api/routes/health.py](../apps/api/atlas/api/routes/health.py)
- [apps/web/src](../apps/web/src)

### Estimated Complexity

Medium to high.

### Estimated Implementation Order

1. Persist or index graph, timeline, and search data.
2. Add metrics and structured operational telemetry.
3. Replace log-only engines with state-backed services where required.
4. Expand backend and frontend test suites.
5. Add smoke and regression coverage for the main investigation flow.

## Milestone 4: Enhancements

### Goal
Improve polish, resilience, and enterprise breadth after the core platform is stable.

### Why It Matters

- These items are valuable, but they should not block production readiness.
- They compound on top of a trusted core and are easiest to deliver once the foundation is stable.

### Dependencies

- Completion of Milestones 1 to 3
- Stable auth, storage, queue, and observability layers
- Provider and collector maturity

### Files Affected

- [apps/api/atlas/modules/intelligence/plugins/enterprise/*.py](../apps/api/atlas/modules/intelligence/plugins/enterprise/)
- [apps/api/atlas/modules/intelligence/plugins/website/*.py](../apps/api/atlas/modules/intelligence/plugins/website/)
- [apps/api/atlas/api/routes/ai.py](../apps/api/atlas/api/routes/ai.py)
- [apps/web/src/components](../apps/web/src/components)
- [apps/web/src/app](../apps/web/src/app)
- [docs/ARCHITECTURE.md](../docs/ARCHITECTURE.md)

### Estimated Complexity

Low to medium individually, but larger in aggregate.

### Estimated Implementation Order

1. Expand AI summaries and analyst assistance using verified data only.
2. Add more collectors and provider adapters.
3. Improve reporting, notifications, and export formats.
4. Refine the design system and UX polish.
5. Expand documentation, runbooks, and deployment maturity.

## Production-First Priority Summary

If the goal is production readiness, the order should be:

1. Milestone 1: Critical foundation
2. Milestone 2: Operational reliability
3. Milestone 3: Observability and quality
4. Milestone 4: Enhancements

Anything outside that sequence should be treated as non-blocking.
