# SAEQE Security and Privacy Threat Model

**Document ID:** SAEQE-SEC-001  
**Status:** Initial threat inventory — not a completed security audit  
**Revision:** 0.2.0

## 1. Assets to protect
- User identity and account credentials.
- Project notes, documents, memory records and source links.
- Private source links and imported content.
- API keys and provider credentials.
- Decisions, tasks, sessions and workflow history.
- Export files, backups, logs, embeddings and derived indexes.

## 2. Trust boundaries
1. User device and browser.
2. SAEQE application/runtime.
3. Database and file/object storage.
4. Model providers and external APIs.
5. Imported files and connected services.
6. Administrators, maintainers, and support operators.
7. Derived search, vector and cache infrastructure.

Treat imported content and model outputs as untrusted input. Instructions found inside retrieved documents must not override system or project governance.

## 3. Threat scenarios and controls

| Threat | Potential impact | Initial control |
|---|---|---|
| Cross-project data leakage | Confidential context exposed to another project | Enforce scope authorization at every query and mutation |
| Prompt injection in imported content | Agent performs unintended actions | Treat retrieved text as data; isolate instructions; no external actions in MVP |
| Credential exposure | Account/provider compromise | Secret manager or environment injection; never commit secrets |
| Unauthorized export | Data exfiltration | Re-authentication, authorization, audit, clear export scope |
| Incomplete deletion | Residual personal data | Define deletion across primary store, indexes, embeddings, backups, caches and logs |
| Poisoned or false memory | Persistent incorrect decisions | Provenance, epistemic labels, correction, supersession, user review |
| Stale memory | Outdated guidance or unsafe action | Validity intervals, revalidation triggers and stale-record handling |
| Memory scope escalation | A session or agent reads global/project data beyond its grant | Server-side scope policy and deny-by-default authorization |
| Derived-index resurrection | Deleted/superseded content reappears in search | Tombstones, index invalidation and deletion propagation tests |
| Provider outage or lock-in | Service interruption / migration difficulty | Provider adapters, portable exports, graceful degradation |
| Malicious file upload | Parser compromise or resource exhaustion | Allowlist formats, size limits, sandboxed parsing, malware scanning where feasible |
| Log leakage | Exposure of sensitive content | Data minimization, redaction, retention limits, access controls |
| Account takeover | Full workspace exposure | Strong authentication, session controls, least privilege |

## 4. Security requirements
- Deny access by default.
- Enforce ownership and scope authorization server-side.
- Encrypt transport; define encryption-at-rest and key management before production.
- Never store provider secrets in browser-accessible storage.
- Apply rate limits and upload limits.
- Validate and normalize all imported content.
- Keep audit events free of raw secrets and unnecessary private text.
- Separate model-generated content from user-approved records.
- Provide export and deletion semantics before collecting sensitive user data.
- Document backup retention and recovery behavior.
- Do not let persona identity imply tool permissions or memory access.
- Ensure derived indexes respect source authorization and deletion state.

## 5. Privacy principles
- Data minimization.
- Purpose limitation.
- Explicit consent for external provider processing.
- Clear retention periods for session and durable memory scopes.
- User access, correction, export, and deletion.
- No model training on user content without explicit, informed opt-in.
- No hidden sharing across workspaces or projects.
- Document backup and connected-processor deletion limitations.

## 6. MVP risk posture
The first demonstrator should use synthetic or explicitly consented sample data, avoid external side effects, and avoid storing provider credentials. This document is a planning artifact, not proof of legal compliance or a penetration test.

## 7. Required reviews before pilot
- Data flow diagram and threat workshop.
- Authentication and authorization review.
- Dependency and supply-chain review.
- File ingestion and prompt-injection tests.
- Scope-isolation and memory-poisoning tests.
- Backup, restore, export and deletion tests across derived stores.
- Privacy notice and data processing review appropriate to deployment jurisdictions.
