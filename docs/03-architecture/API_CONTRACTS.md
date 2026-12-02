# SAEQE API Contracts — Initial Draft

**Document ID:** SAEQE-ENG-002  
**Status:** PROPOSED — no API implementation exists  
**Revision:** 0.2.0

## 1. API principles
- Version public contracts (initial namespace: /api/v1).
- JSON request/response bodies with documented schemas.
- Authenticate every non-public request.
- Authorize every resource by workspace/project/session scope.
- Validate input and enforce size limits.
- Return stable error codes; do not expose secrets or stack traces.
- Use idempotency keys for retryable create operations where appropriate.
- Record audit events for consequential mutations.
- Memory record payloads conform to the proposed Memory Record JSON Schema v1.0.

## 2. Candidate endpoints

| Method | Path | Purpose |
|---|---|---|
| POST | /api/v1/workspaces | Create workspace |
| GET | /api/v1/workspaces | List accessible workspaces |
| POST | /api/v1/projects | Create project |
| GET | /api/v1/projects/{project_id} | Read project |
| POST | /api/v1/projects/{project_id}/sources | Register/import source |
| POST | /api/v1/projects/{project_id}/context-items | Create typed context/memory item |
| GET | /api/v1/projects/{project_id}/search | Search project context |
| GET | /api/v1/memory/search | Search authorized memory scopes |
| POST | /api/v1/projects/{project_id}/decisions | Create decision |
| PATCH | /api/v1/decisions/{decision_id} | Update decision status/content |
| POST | /api/v1/projects/{project_id}/tasks | Create task |
| POST | /api/v1/sessions | Create bounded session |
| POST | /api/v1/sessions/{session_id}/context-packets | Generate versioned context packet |
| GET | /api/v1/projects/{project_id}/export | Export project data |
| POST | /api/v1/context-items/{item_id}/supersede | Supersede a context/memory item |
| DELETE | /api/v1/context-items/{item_id} | Delete context item under retention policy |

These are proposed resource names, not deployed routes.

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
- SCOPE_VIOLATION
- PROVENANCE_REQUIRED
- STALE_RECORD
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
- scope_kind and scope_id
- project_id (when applicable)
- epistemic_status and lifecycle_status
- source_reference(s)
- valid_from / valid_until (when present)
- updated_at
- retrieval_reason or matched fields
- generated-content indicator where applicable

Never return generated summaries without indicating their generated nature and source links. Conflicting records must be visible when material.

## 6. Approval and side effects
The v0.1 demonstrator has no external action endpoints. Future integrations must define scopes, consent, confirmation, idempotency, audit, and rollback/compensation behavior before release.

## 7. Contract validation
Before implementation, define OpenAPI schemas, authentication model, pagination, filtering, sorting, versioning, scope authorization and integration tests. The JSON Schema file is a proposed data contract and is not yet enforced by an API runtime.
