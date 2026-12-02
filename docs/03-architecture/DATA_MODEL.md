# SAEQE Data Model — MVP Draft

**Document ID:** SAEQE-ENG-001  
**Status:** PROPOSED — validate before implementation  
**Revision:** 0.2.0

## 1. Modeling principles
- Stable identifiers; never use titles as primary keys.
- Explicit workspace/project scope on all project-owned records.
- Store source records separately from generated summaries.
- Preserve provenance and version history for decisions and memory.
- Support export, correction, supersession and deletion from the first schema.
- Avoid collecting personal data that is not required for the selected use case.
- A logical memory record reuses the ContextItem envelope; do not duplicate the same fact in a parallel memory table.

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
- project_id (nullable only for explicitly authorized workspace/global sources)
- source_type
- source_uri (nullable)
- source_title
- captured_at
- content_hash
- trust_notes

### ContextItem
- id
- workspace_id
- project_id (nullable for workspace/global/session-scoped records under explicit policy)
- scope_kind (global / workspace / project / session)
- scope_id
- record_type
- source_id (nullable)
- source_refs (one or more provenance references in the portable contract)
- title
- body
- epistemic_status (confirmed / proposed / assumption / unknown / blocked / superseded)
- lifecycle_status (active / superseded / archived / tombstoned)
- confidence (optional numeric score with documented meaning)
- valid_from (nullable)
- valid_until (nullable)
- version
- created_at
- updated_at
- supersedes_id (nullable)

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

### Session
- id
- workspace_id
- project_id (nullable)
- agent_id (nullable)
- status
- started_at
- ended_at (nullable)
- context_policy_id (nullable)

### ContextPacket
- id
- session_id
- project_id (nullable)
- packet_version
- generated_at
- content
- source_record_ids
- next_action
- content_hash (optional)

### AuditEvent
- id
- workspace_id
- actor_type
- actor_id (nullable)
- action
- target_type
- target_id
- occurred_at
- outcome
- metadata (redacted; no secrets or unnecessary private text)

## 3. Relationships
- Workspace 1:N Project
- Workspace 1:N Session
- Project 1:N Source, ContextItem, Decision, Task and ContextPacket
- Source 1:N ContextItem (or a provenance join for multiple sources)
- Session 1:N ContextPacket
- ContextItem may supersede another ContextItem
- AuditEvent references a workspace and target object by type/id

## 4. Data lifecycle
Capture → validate → classify → authorize → store → retrieve → use → correct/supersede/export/delete.

Generated content must retain links to the source records used to produce it. A summary is not a replacement for its source. Derived indexes and embeddings must be rebuildable and covered by deletion semantics.

## 5. Scope and integrity constraints
- Global records are user-controlled and must not contain project-specific confidential details by default.
- Project records cannot be retrieved by another project without explicit authorization.
- Session records have bounded retention and are promoted only through an explicit classification step.
- A confirmed record must have traceable provenance or an explicit user-confirmation source.
- Superseded and tombstoned records must not reappear in ordinary retrieval.
- Conflicts are represented, not silently flattened.

## 6. Open design questions
- Single-user local database versus multi-user tenancy.
- Soft deletion versus hard deletion and backup retention semantics.
- Event sourcing versus conventional audit table.
- Full-text search first; vector retrieval only after evaluation demonstrates value.
- Encryption at rest, key ownership, and recovery model.
- Attachment storage and content-size limits.
- Exact relational representation for multiple provenance references and record relations.

## 7. Implementation gate
Do not freeze this model until target platform, authentication, retention policy, authorization rules and MVP workflows are approved. This is a proposed logical model, not an implemented schema or migration.
