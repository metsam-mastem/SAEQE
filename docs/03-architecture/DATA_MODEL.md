# SAEQE Data Model — MVP Draft

**Document ID:** SAEQE-ENG-001  
**Status:** PROPOSED — validate before implementation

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

### ContextItem
- id
- project_id
- source_id (nullable)
- item_type
- title
- body
- epistemic_status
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

### ContextPacket
- id
- project_id
- packet_version
- generated_at
- content
- source_record_ids
- next_action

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
- metadata (redacted; no secrets)

## 3. Relationships
- Workspace 1:N Project
- Project 1:N Source, ContextItem, Decision, Task, ContextPacket
- Source 1:N ContextItem
- ContextItem may supersede another ContextItem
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
