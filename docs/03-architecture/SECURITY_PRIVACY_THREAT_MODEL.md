# SAEQE Security and Privacy Threat Model

**Document ID:** SAEQE-SEC-001  
**Status:** Initial threat inventory — not a completed security audit

## 1. Assets to protect
- User identity and account credentials.
- Project notes, documents, and memory records.
- Private source links and imported content.
- API keys and provider credentials.
- Decisions, tasks, and workflow history.
- Export files, backups, logs, and derived indexes.

## 2. Trust boundaries
1. User device and browser.
2. SAEQE application/runtime.
3. Database and file/object storage.
4. Model providers and external APIs.
5. Imported files and connected services.
6. Administrators, maintainers, and support operators.

Treat imported content and model outputs as untrusted input. Instructions found inside retrieved documents must not override system or project governance.

## 3. Threat scenarios and controls

| Threat | Potential impact | Initial control |
|---|---|---|
| Cross-project data leakage | Confidential context exposed to another project | Enforce exact scope grants at every query and mutation; no wildcard grants |
| Global-memory overreach | User-level context silently exposed to every workspace | Require explicit global-scope grant; never inherit global access implicitly |
| Scope-confusion / record relocation | Record moved across project boundaries without review | Make record owning scope immutable; create a derived record with provenance instead |
| Context-packet over-collection | Handoff packet includes unrelated or unauthorized records | Build packets only from server-resolved authorized scopes; include source record IDs |
| Stale context-packet snapshot | Updated or deleted memory persists in a saved local handoff | Invalidate local packet snapshots when source records are updated, superseded or deleted; separately cover exports/backups in production |
| Audit-content leakage | Sensitive memory copied into audit logs | Store identifiers and action metadata only; never raw statement/body content |
| Prompt injection in imported content | Agent performs unintended actions | Treat retrieved text as data; isolate instructions; no external actions in MVP |
| Credential exposure | Account/provider compromise | Secret manager or environment injection; never commit secrets |
| Unauthorized export | Data exfiltration | Re-authentication, authorization, audit, clear export scope |
| Incomplete deletion | Residual personal data | Define deletion across primary store, indexes, backups, and logs |
| Poisoned or false memory | Persistent incorrect decisions | Provenance, status labels, correction, supersession, user review |
| Provider outage or lock-in | Service interruption / migration difficulty | Provider adapters, portable exports, graceful degradation |
| Malicious file upload | Parser compromise or resource exhaustion | Allowlist formats, size limits, sandboxed parsing, malware scanning where feasible |
| Log leakage | Exposure of sensitive content | Data minimization, redaction, retention limits, access controls |
| Account takeover | Full workspace exposure | Strong authentication, session controls, least privilege |

## 4. Security requirements
- Deny access by default.
- Enforce ownership and exact workspace/project/global authorization server-side.
- Treat a MemoryStore allowed-scope set as a capability supplied only by a trusted authorization layer; never accept it directly from an untrusted client.
- Encrypt transport; define encryption-at-rest and key management before production.
- Never store provider secrets in browser-accessible storage.
- Apply rate limits and upload limits.
- Validate and normalize all imported content.
- Keep audit events free of raw secrets and unnecessary private text.
- Separate model-generated content from user-approved records.
- Provide export and deletion semantics before collecting sensitive user data.
- Define deletion propagation across primary storage, backups, exports, caches and derived indexes before production use.
- Document backup retention and recovery behavior.

## 5. Privacy principles
- Data minimization.
- Purpose limitation.
- Explicit consent for external provider processing.
- Clear retention periods.
- User access, correction, export, and deletion.
- No model training on user content without explicit, informed opt-in.
- No hidden sharing across workspaces or projects.

## 6. MVP risk posture
The first demonstrator should use synthetic or explicitly consented sample data, avoid external side effects, and avoid storing provider credentials. The current SQLite library is a local demonstrator, not proof of production authorization, encryption, backup deletion or legal compliance. This document is a planning artifact, not a penetration test.

## 7. Required reviews before pilot
- Data flow diagram and threat workshop.
- Authentication and authorization review.
- Dependency and supply-chain review.
- File ingestion and prompt-injection tests.
- Backup, restore, export, and deletion tests.
- Privacy notice and data processing review appropriate to deployment jurisdictions.
