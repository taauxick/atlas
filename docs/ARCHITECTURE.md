# Atlas Architecture

## Layered Architecture

```
Client (Next.js)
    ↓
API Routes (thin controllers)
    ↓
Service Layer (business logic)
    ↓
Repository Layer (data access)
    ↓
Database / Cache / Queue
```

## Standard API Response

All endpoints return:

```json
{
  "success": true,
  "message": "OK",
  "data": {},
  "errors": null,
  "meta": {}
}
```

## Collector Plugin Structure

```
modules/collectors/plugins/{name}/
├── manifest.json    # id, name, version, targetTypes, cacheTtlSeconds
├── config.py        # Typed configuration
├── collector.py     # build_collector(manifest) → Collector
├── normalizer.py    # Data normalization
└── tests.py         # Unit tests
```

Plugins are auto-discovered by `CollectorRegistry` from `manifest.json`.

## Key Modules

| Module | Purpose |
|--------|---------|
| `core/response.py` | Standard response envelope |
| `core/exceptions.py` | Structured error hierarchy |
| `core/cache.py` | Redis TTL caching |
| `middleware/rate_limit.py` | Request rate limiting |
| `audit/logger.py` | Audit event recording |
| `services/` | Business logic |
| `repositories/` | Data access |
| `integrations/` | External API adapters |

## Observability

- Structured logging via structlog
- Health check at `/health`
- Audit events on all mutations

## CI/CD

GitHub Actions runs pytest (backend) and lint/build (frontend) on every push.
