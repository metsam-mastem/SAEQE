# NEXUS Runtime Implementation Baseline

**Document ID:** SAEQE-IMPL-NEXUS-0001  
**Version:** 0.1.0  
**Status:** LOCAL RUNTIME SLICE — self-hosted MVP not yet released

## Implemented in this slice

- Scoped agent/persona registration and retrieval using the trusted host ScopeAuthorizer.
- Persistent mission records with versioned lifecycle and optimistic concurrency.
- Mission-to-session linkage using the SAEQE SessionStore.
- Explicit mission states: draft, proposed, authorized, queued, running, paused, blocked, succeeded, failed, cancelled and expired.
- High-risk capability authorization requires an injected approval-verifier callback. Without it, elevated capabilities fail closed.
- One executable internal capability: `memory.search`, delegated to MemoryService and therefore constrained by the authenticated principal's exact grants.
- Mission events store minimized evidence such as capability name, query digest and result count; raw query text is not copied into the event payload.
- Provider-neutral `ModelAdapter` interface and OpenAI-compatible chat-completion adapter for hosted or self-hosted endpoints.
- Model-assisted mission plan drafting. Model output is returned as a draft and is never executed as a tool call by this component.

## Security boundaries

- The runtime requires a trusted MemoryPrincipal and ScopeAuthorizer supplied by the host.
- Agent/persona identity never grants user authority.
- Mission scope must match the registered agent's exact scope.
- Unknown capabilities are not executable through the implemented gateway.
- External capabilities remain disabled unless an approval verifier is configured and confirms the action-specific approval.
- Retrieved content and model outputs remain untrusted data.
- Model adapter endpoints and API keys must be configured by the host; credentials must not be committed.

## Not implemented / not claimed

- Authenticated WSGI routes now expose agent registration/read, mission create/read/transition, plan drafting, bounded memory search and mission events (PR #48; CI evidence pending at document authoring).\n- No production agent UI, channel adapter, messaging integration or webhook verification.
- No general arbitrary tool execution, shell access, browser automation or unrestricted autonomy.
- No deployed Core identity issuer or production approval service.
- Mission state and linked session checkpoint updates share one SQLite transaction; a missing or stale linked session rolls back the mission transition.
- No model provider has been configured or production-tested by this repository change.
- No self-hosted container/package, monitoring, rate limiting, backup policy or production runbook is included.

## MVP acceptance still required

1. Connect the actual Core issuer and approval service.
2. Add a configured model provider and verify cost, timeout, failure and retry behavior.
3. Add a second capability only after schema, risk class, scope and approval policy are declared.
4. Add end-to-end restart/resumption and partial-failure recovery tests.
5. Package and deploy one self-hosted instance with health, metrics, backup/restore and rollback.
