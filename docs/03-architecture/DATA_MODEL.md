# SAEQE Data Model — MVP Draft

**Document ID:** SAEQE-ENG-001  
**Status:** PROPOSED — local Memory & Continuity slice implemented; production model remains open

## 1. Modeling principles
- Stable identifiers; never use titles as primary keys.
- Explicit workspace/project scope on all project-owned records.
- Store source records separately from generated summaries.
- Preserve provenance and version history for decisions and memory.
- Support export, correction, and deletion from the first schema.
- Avoid collecting personal data that is not required for the selected use case.

## 2. Core entities

### User
- id
- created_at
- account_status

### Workspace
- id
- owner_user_id
- name
- created_at
- updated_at

### Project
- id
- workspace_id
- name
- description
- status
- created_at
- updated_at

### Source
- id
- project_id
- source_type
- source_uri (nullable)
- source_title
- captured_at
- content_hash
- trust_notes

### ContextItem (canonical envelope)
- id / record_id (stable)
- scope_kind (global / workspace / project / session / knowledge)
- scope_id (exact owning identity)
- source_id (nullable)
- item_type / record_type
- title / statement
- body
- epistemic_status
- lifecycle_status
- provenance[]
- version
- created_at / updated_at
- valid_from / valid_until (nullable)
- confidence / limitations (optional)
- supersedes_id (nullable)
- generated lineage (optional)

A MemoryRecord is a ContextItem selected for continuity use, not a duplicate canonical entity. The portable contract is the Memory Record JSON Schema v1.0. The current SQLite library persists this envelope and enforces exact scope grants at its service boundary.

### Decision
- id
- project_id
- decision_key
- status
- context
- decision_text
- rationale
- approver_id (nullable)
- approved_at (nullable)
- created_at
- updated_at

### Task
- id
- project_id
- title
- description
- status
- priority
- due_at (nullable)
- created_at
- updated_at

### ContextPacket
- id / packet_id
- packet_version
- exact_scope_grants
- generated_at
- payload (portable snapshot)
- source_record_ids
- next_action

The local SQLite slice persists packet snapshots and source-record membership. A packet is invalidated when any included source record is updated, superseded or deleted. This invalidation covers the local database only, not exports or backups.

### AuditEvent
- id
- workspace_id / scope_kind / scope_id
- actor_type
- actor_id (nullable)
- action
- target_type
- target_id
- occurred_at
- outcome
- metadata (redacted; no secrets)

The local memory slice records create/update/delete metadata without copying record content into the audit table.

## 3. Relationships
- Workspace 1:N Project
- Project 1:N Source, ContextItem, Decision, Task, ContextPacket
- Source 1:N ContextItem
- ContextItem may supersede another ContextItem; supersession preserves the prior record and creates an explicit replacement relation
- AuditEvent references a workspace and target object by type/id

## 4. Data lifecycle
Capture → validate → classify → store → retrieve → use → correct/export/delete.

Generated content must retain links to the source records used to produce it. A summary is not a replacement for its source.

## 5. Open design questions
- Single-user local database versus multi-user tenancy.
- Soft deletion versus hard deletion and backup retention semantics.
- Event sourcing versus conventional audit table.
- Full-text search first; vector retrieval only after evaluation demonstrates value.
- Encryption at rest, key ownership, and recovery model.
- Attachment storage and content-size limits.

## 6. Implementation gate
Do not freeze this model until target platform, authentication, retention policy, and MVP workflows are approved.
