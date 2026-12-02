# SAEQE API Contracts — Initial Draft

**Document ID:** SAEQE-ENG-002  
**Status:** PROPOSED — no API implementation exists

## 1. API principles
- Version public contracts (initial namespace: /api/v1).
- JSON request/response bodies with documented schemas.
- Authenticate every non-public request.
- Authorize every resource by workspace/project scope.
- Validate input and enforce size limits.
- Return stable error codes; do not expose secrets or stack traces.
- Use idempotency keys for retryable create operations where appropriate.
- Record audit events for consequential mutations.

## 2. Candidate endpoints

| Method | Path | Purpose |
|---|---|---|
| POST | /api/v1/workspaces | Create workspace |
| GET | /api/v1/workspaces | List accessible workspaces |
| POST | /api/v1/projects | Create project |
| GET | /api/v1/projects/{project_id} | Read project |
| POST | /api/v1/projects/{project_id}/sources | Register/import source |
| POST | /api/v1/projects/{project_id}/context-items | Create context item |
| GET | /api/v1/projects/{project_id}/search | Search project context |
| POST | /api/v1/projects/{project_id}/decisions | Create decision |
| PATCH | /api/v1/decisions/{decision_id} | Update decision status/content |
| POST | /api/v1/projects/{project_id}/tasks | Create task |
| POST | /api/v1/projects/{project_id}/context-packets | Generate context packet |
| GET | /api/v1/projects/{project_id}/export | Export project data |
| DELETE | /api/v1/context-items/{item_id} | Delete context item |

These are proposed resource names, not deployed routes. The current MemoryStore is a local Python library and exposes no HTTP endpoints.

## 3. Standard response envelope (illustrative)
Success:
- data
- request_id
- meta (optional pagination/version)

Error:
- error.code
- error.message
- error.details (safe validation details only)
- request_id

## 4. Initial error codes
- AUTH_REQUIRED
- ACCESS_DENIED
- RESOURCE_NOT_FOUND
- VALIDATION_ERROR
- CONFLICT
- RATE_LIMITED
- PAYLOAD_TOO_LARGE
- EXPORT_FAILED
- RETENTION_LIMITATION
- INTERNAL_ERROR

## 5. Search response requirements
Each result should include:
- record_id
- title
- excerpt
- project_id
- epistemic_status
- source_reference
- updated_at
- retrieval_reason or matched fields

Never return generated summaries without indicating their generated nature and source links.

## 6. Approval and side effects
The v0.1 demonstrator has no external action endpoints. Future integrations must define scopes, consent, confirmation, idempotency, audit, and rollback/compensation behavior before release.

## 7. Memory & Continuity candidate operations

| Method | Path | Purpose | Status |
|---|---|---|---|
| POST | /api/v1/scopes/{scope_kind}/{scope_id}/memory-records | Create or revise a scoped ContextItem | Proposed |
| GET | /api/v1/scopes/{scope_kind}/{scope_id}/memory-records/{record_id} | Read an authorized record | Proposed |
| GET | /api/v1/memory-search | Search only within server-resolved grants | Proposed |
| POST | /api/v1/context-packets | Assemble a continuity packet from authorized active records | Proposed |
| GET | /api/v1/context-packets/{packet_id}/export | Export a packet/record bundle | Proposed |
| DELETE | /api/v1/memory-records/{record_id} | Delete under retention and audit policy | Proposed |

Never accept client-supplied allowed_scopes as authorization. The authenticated server resolves workspace/project/global grants and passes exact grants to the storage adapter.

## 8. Contract validation
Before HTTP implementation, define OpenAPI schemas, authentication model, pagination, filtering, sorting, versioning, rate limits and integration tests. The local Python library has unit tests for exact-scope access, validation, search, export, delete and context-packet filtering; these do not prove an HTTP authorization layer.
