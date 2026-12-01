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
| Cross-project data leakage | Confidential context exposed to another project | Enforce project scope at every query and mutation |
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
- Enforce ownership and project authorization server-side.
- Encrypt transport; define encryption-at-rest and key management before production.
- Never store provider secrets in browser-accessible storage.
- Apply rate limits and upload limits.
- Validate and normalize all imported content.
- Keep audit events free of raw secrets and unnecessary private text.
- Separate model-generated content from user-approved records.
- Provide export and deletion semantics before collecting sensitive user data.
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
The first demonstrator should use synthetic or explicitly consented sample data, avoid external side effects, and avoid storing provider credentials. This document is a planning artifact, not proof of legal compliance or a penetration test.

## 7. Required reviews before pilot
- Data flow diagram and threat workshop.
- Authentication and authorization review.
- Dependency and supply-chain review.
- File ingestion and prompt-injection tests.
- Backup, restore, export, and deletion tests.
- Privacy notice and data processing review appropriate to deployment jurisdictions.
