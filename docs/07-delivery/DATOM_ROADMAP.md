# DATOM Delivery Roadmap

**Status:** PROPOSED — sequencing baseline  
**Owner:** SAEQE  
**Rule:** no phase is complete without reproducible evidence.

| Phase | Deliverable | Exit evidence |
|---|---|---|
| D0 — Foundation | product boundary, threat model, capability taxonomy, UI prototype | architecture review and accepted contracts |
| D1 — Local host | desktop bootstrapper, supervisor, loopback gateway, diagnostics | clean install/uninstall/upgrade tests on Windows/Linux/macOS |
| D2 — Workspace & Git | safe workspace manager, Git adapter, repository browser, backup/export | repository lifecycle integration tests |
| D3 — Workflow runtime | DAG engine, run journal, cancellation, retries, budgets, policy broker | deterministic workflow and failure-injection tests |
| D4 — Sandboxed tools | Python/Node first; then C/C++/Rust and platform-specific toolchains | isolation, quota and supply-chain tests |
| D5 — Knowledge & agents | SAEQE Knowledge bridge, NEXUS mission adapter, MCP adapter | scope isolation and prompt-injection tests |
| D6 — Device federation | QR pairing, LAN TLS, device roles, revoke, optional relay | multi-device security and network-loss tests |
| D7 — Mobile host | Android host/service and storage adapter; iOS constraints documented | device-matrix and lifecycle tests |
| D8 — Commercial readiness | license/SBOM, privacy, accessibility, threat review, support and release process | independent review and signed release evidence |

## Platform truth

A static HTML file can preview the experience but cannot install host dependencies or run persistent services. Desktop is the first practical host for full Git, toolchains and sandbox execution. Android is a distinct host target with scoped storage and background-service limits. iOS build output requires supported Apple build infrastructure; remote builders may be used only as explicit, authenticated adapters.

## Automation policy

Routine detection, diagnostics, reversible setup, local indexing, tests, backups and bounded internal workflows may run automatically under granted policy. Public sharing, external pushes, publishing, permission changes, credential changes and destructive operations require an explicit approval record.

## Release rule

Do not label a phase "done" based on documentation or UI alone. Publish the exact platform matrix, known limitations, test results, dependency inventory, rollback path and security status.
