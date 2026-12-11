# DATOM — Local-First Workspace & Execution Architecture

**Document ID:** SAEQE-ARCH-DATOM-0001  
**Version:** 0.1.0  
**Status:** PROPOSED IMPLEMENTATION BASELINE  
**Product ownership:** SAEQE  
**Capability boundary:** Local workspace, developer environment, repository hosting and device federation

## 1. Product definition

DATOM is the local-first workspace and execution environment within SAEQE. It presents one minimal browser experience while a separately installed, least-privilege host runtime manages files, repositories, approved tools, workflows and network access. DATOM is not a second product identity, a browser-only installer, or an unrestricted remote shell.

The browser is the experience surface. The host runtime is the authority for operating-system capabilities. SAEQE Core remains authoritative for identity, consent, canonical memory, authorization and audit policy. NEXUS remains the bounded agent and mission runtime. DATOM exposes capabilities through explicit contracts; it does not duplicate their responsibilities.

## 2. User outcome

A user should be able to describe an outcome—create a project, inspect a repository, run a test, build an artifact, or share a workspace—and receive a traceable workflow with minimal manual configuration. DATOM detects its host capabilities, proposes a safe execution plan, provisions only approved dependencies, and reports what it could and could not do.

"Autonomous" means automatic discovery, planning, reversible setup, retries, health checks and routine low-risk execution inside granted boundaries. It never means silent privilege escalation, unrestricted code execution, hidden network exposure, or unapproved destructive/external actions.

## 3. Logical architecture

1. **DATOM Experience:** responsive, keyboard-accessible web UI; command palette; workspace, project, run, repository, knowledge and sharing views.
2. **Local Gateway:** loopback-only HTTP API, origin validation, short-lived pairing/session tokens, request limits and typed routes.
3. **Host Supervisor:** installation detection, capability inventory, lifecycle management, health checks, update channel, logs and graceful shutdown.
4. **Workspace Service:** project roots, filesystem allowlists, file operations, snapshots, quotas and recovery metadata.
5. **Repository Service:** Git CLI/libgit2 adapter, bare repository hosting, worktrees, refs, commit graph, hooks policy and export/import.
6. **Workflow Engine:** declarative DAGs, typed inputs/outputs, state machine, retries, deadlines, cancellation, idempotency and event journal.
7. **Capability Broker:** signed/declared tool manifests, permission scopes, risk classes, sandbox profiles and policy decisions.
8. **Execution Runners:** isolated process/container/WASM runners selected by host capability; no browser-side shell execution.
9. **Knowledge Bridge:** references SAEQE Knowledge ContextItems and provenance; DATOM caches only scoped, policy-approved working metadata.
10. **Federation Gateway:** LAN pairing, TLS, device identity, per-device capabilities, revocation and relay/tunnel adapters disabled by default.
11. **Observability & Recovery:** structured redacted logs, audit correlation IDs, health, backup/restore and crash recovery.

## 4. Deployment profiles

- **Browser preview:** static UI only; no host filesystem, Git server, compiler or network daemon. This is the current prototype profile.
- **Android host:** Android app/service wrapper with app-private storage and explicit foreground/background lifecycle constraints. Browser-only Android cannot guarantee persistent services or arbitrary filesystem access.
- **Desktop host:** signed installer/launcher for Windows, Linux and macOS; creates a user-scoped DATOM directory, installs/verifies managed components, starts the local gateway and opens the browser.
- **LAN host:** desktop or Android host exposes selected services to paired devices over a private network. Binding to non-loopback interfaces is off until pairing and firewall checks succeed.
- **Remote/hybrid:** optional authenticated relay or user-provided server; never required for local operation and never silently enabled.

The installer detects OS, architecture, writable storage, free space, existing installations, runtime prerequisites and network state. It records a dry-run plan before changes, uses checksums/signatures for artifacts, writes a manifest, supports rollback, and never overwrites unknown user data.

## 5. Browser ↔ host trust boundary

A plain HTML file cannot install software, create arbitrary folders, start a persistent server, install Docker or invoke compilers. Browser APIs are sandboxed. Therefore installation and privileged execution belong to a native host installer/runtime. The UI communicates only with an authenticated local gateway.

Gateway requirements:
- Bind to 127.0.0.1/::1 by default.
- Validate Host and Origin; reject DNS-rebinding and unexpected origins.
- Use unpredictable, short-lived pairing tokens and rotate sessions.
- Require explicit pairing for another device; never expose the gateway merely because a hotspot exists.
- Use TLS for LAN traffic, device-bound credentials, replay protection and revocation.
- Apply CSRF protection, strict CORS allowlists, request/body limits and rate limits.
- Do not expose shell, arbitrary path, environment dump, secrets or generic proxy endpoints.

## 6. Repository and artifact model

A workspace may contain multiple repositories. Each repository retains its own history, license, owner and lifecycle. Bare Git repositories are served only through authenticated Git smart-HTTP/SSH adapters; do not implement a bespoke Git protocol. Browser UI uses typed repository APIs. Push/pull operations enforce branch policy, object-size limits, hook policy and audit logging.

Artifact builds are reproducible workflow outputs with source commit, toolchain manifest, dependency lockfiles, build logs, test results, SBOM, signatures where supported and provenance metadata. Outputs are stored separately from source trees.

## 7. Workflow model

Workflow definition is declarative and versioned. Every run has: run ID, initiating principal, workspace/project scope, definition version, input digest, capability grants, policy decision, budget, state, timestamps, logs, artifacts and retry lineage.

States: CREATED → VALIDATING → AUTHORIZED → QUEUED → RUNNING → (WAITING | PAUSED | BLOCKED) → SUCCEEDED | FAILED | CANCELLED | EXPIRED.

Retries are bounded and only occur for declared retryable failures. Steps must be idempotent or declare compensation. Cancellation propagates to child processes. Unknown capability, invalid signature, missing permission or policy uncertainty fails closed.

## 8. Tooling strategy

Capabilities are adapters, not hard dependencies. Candidate families include Git; editor integration (VS Code-compatible protocol/extensions); Python, Node, C/C++, Rust and Java toolchains; Android SDK/Gradle; Apple build tools only on supported Apple hosts; container engines such as Podman/Docker where installed; WASM runtimes; MCP-compatible tool adapters; and provider-neutral model adapters.

RUG/RIG labels from the initial request are not yet mapped to verified standards or concrete interfaces. They remain unresolved vocabulary, not assumed dependencies. "MPC" is treated as a possible reference to MCP, pending confirmation. DATOM must not bundle proprietary tools or imply that an iPhone app can be compiled on unsupported hosts.

## 9. Commercial and licensing boundary

Use an adapter-first architecture and maintain a component inventory with version, source, license, notices, vulnerability status, provenance and replacement plan. Prefer permissive components where technically suitable; review copyleft obligations and redistribution terms before bundling. Docker, VS Code, Android SDK, Apple toolchains, compilers, model weights and hosted APIs have distinct licensing and platform terms. Do not promise universal free commercial use. Commercial readiness requires legal/license review, SBOM, dependency scanning, signed releases, support policy, privacy terms and security testing.

## 10. Acceptance criteria for the first host MVP

- Detect host OS, architecture, storage and prerequisites without requesting manual path entry.
- Create a user-scoped DATOM home only after presenting a clear plan and preserving existing content.
- Start/stop/restart a loopback gateway and report health.
- Pair a browser UI to the local runtime using a short-lived token.
- Create a workspace and Git repository, commit a file, inspect status/log and export a bundle.
- Run one allowlisted workflow in a restricted runner; deny path traversal and arbitrary command requests.
- Record correlated audit events without secrets or raw sensitive content.
- Recover from process restart and verify backup/restore.
- Pass automated tests for auth, origin validation, scope isolation, path containment, quotas, cancellation and policy denial.

## 11. Explicit non-claims

The browser prototype is not an installer or server. This architecture document does not establish that Android background hosting, desktop installers, LAN federation, container isolation, compilers, iOS builds, production authentication or commercial compliance are implemented. Each capability must be demonstrated by executable tests on its target platform.
