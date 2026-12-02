# Authenticated Memory API Runtime

**Document ID:** SAEQE-API-MEM-0001  
**Version:** 0.1.0  
**Status:** IMPLEMENTATION BASELINE — local/self-hosted resource-server adapter

## Purpose and boundary

The package exposes the existing `MemoryService` through a dependency-free WSGI adapter. It verifies bearer tokens issued by a trusted SAEQE Core identity service and authorizes records only within exact signed scope grants.

This is a resource server, not a login provider, token issuer, user directory or production identity platform. The Core issuer must authenticate the human, resolve current consent and permissions, then mint a short-lived token specifically for audience `saeqe-memory`.

## Token profile

- Compact JWT, algorithm fixed to HS256; `alg=none` and algorithm negotiation are rejected.
- Required claims: `iss`, `aud`, `sub`, `exp`, `nbf`, `scope_grants`.
- `scope_grants` is a non-empty array of exact `{kind,id}` objects; wildcard grants are not supported.
- Supported scope kinds: global, workspace, project, session and knowledge.
- Issuer and audience are configured out-of-band by the host.
- HMAC key must contain at least 32 bytes and be injected by a secret manager/environment; never commit it.
- Tokens should be short-lived. The resource server does not issue tokens or implement revocation/refresh.

Example claims (illustrative only; not a valid token):

```json
{
  "iss": "https://core.example.invalid",
  "aud": "saeqe-memory",
  "sub": "user-opaque-id",
  "nbf": 1796169600,
  "exp": 1796170200,
  "scope_grants": [
    {"kind": "project", "id": "project-opaque-id"}
  ]
}
```

The verified principal is created inside the authenticator. Request bodies cannot set principal identity or authorization grants. The ScopeAuthorizer consumes only the verified token claims.

## HTTP surface

| Method | Path | Purpose |
|---|---|---|
| GET | `/healthz` | Liveness only; no private data |
| GET | `/api/v1/memory/search?q=...` | Scoped search |
| GET | `/api/v1/memory/export` | Export records within signed grants |
| POST | `/api/v1/memory/records` | Create/update a validated record |
| GET | `/api/v1/memory/records/{record_id}` | Read a scoped record |
| DELETE | `/api/v1/memory/records/{record_id}` | Delete a scoped record |
| POST | `/api/v1/context-packets` | Create a context packet |
| GET | `/api/v1/context-packets/{packet_id}` | Read a scoped packet |\n| POST | `/api/v1/agents` | Register a scoped agent/persona |\n| GET | `/api/v1/agents/{agent_id}` | Read a scoped agent/persona |\n| POST | `/api/v1/missions` | Create a mission linked to a session |\n| GET | `/api/v1/missions/{mission_id}` | Read a scoped mission |\n| POST | `/api/v1/missions/{mission_id}/transition` | Advance mission state with version check |\n| POST | `/api/v1/missions/{mission_id}/plan` | Draft a model-assisted plan without tool execution |\n| POST | `/api/v1/missions/{mission_id}/capabilities/memory.search` | Execute the bounded internal memory-search capability |\n| GET | `/api/v1/missions/{mission_id}/events` | Read content-minimized mission events |

Responses are JSON and include `Cache-Control: no-store` and `X-Content-Type-Options: nosniff`. Request bodies are bounded (default 1 MiB). Error responses do not disclose stack traces or private record contents.

## Local self-hosted wiring

```python
import os
from wsgiref.simple_server import make_server

from saeqe_memory import MemoryService, MemoryStore
from saeqe_memory.auth import HMACBearerAuthenticator, VerifiedClaimsScopeAuthorizer
from saeqe_memory.http_api import create_app

store = MemoryStore("./var/saeqe-memory.sqlite3")
store.initialize()
service = MemoryService(store, VerifiedClaimsScopeAuthorizer())
authenticator = HMACBearerAuthenticator(
    secret=os.environ["SAEQE_CORE_HS256_SECRET"].encode("utf-8"),
    issuer=os.environ["SAEQE_CORE_ISSUER"],
    audience="saeqe-memory",
)
app = create_app(service, authenticator)

# Bind to loopback; terminate TLS at a hardened reverse proxy.
with make_server("127.0.0.1", 8765, app) as server:
    server.serve_forever()
```

The sample is a development wiring example. Production deployment requires a hardened WSGI server, TLS reverse proxy, secret rotation, rate limits, structured redacted audit, monitoring, process supervision, backup/restore and incident procedures.

## Security limitations and required hardening

- HS256 assumes secure shared-key distribution between Core and the resource server. Prefer asymmetric issuer verification/JWKS when the identity platform is selected.
- No login, refresh, revocation list, multi-key rotation or device/session management is included.
- The API is not rate-limited and must not be exposed directly to the public internet. NEXUS routes are enabled only when the host injects a configured NexusRuntime instance.
- SQLite data is not encrypted at rest by this adapter.
- Backup-aware deletion, retention scheduler, key rotation and disaster recovery remain WP-017.
- The API does not yet expose mission execution, agent registry or arbitrary tool invocation.
- Only a signed scope claim can authorize access; the caller cannot add scopes through query parameters or JSON.

## Verification

The CI test suite covers missing/forged/expired/wrong-audience tokens, duplicate grants, exact-scope denial, record creation/read and body-size rejection. A passing unit suite verifies this local resource-server boundary; it does not certify an external Core issuer or production deployment.
