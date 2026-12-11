# SAEQE-ADR-006 — DATOM Local-First Workspace Boundary

- **Status:** PROPOSED — owner review required
- **Date:** 2026-12-09
- **Decision class:** D2 — product/architecture
- **Related:** DATOM Local Workspace Architecture, DATOM Security Model, NEXUS Platform Runtime Baseline

## Context

The owner requests a minimal browser-based experience backed by a self-configuring local runtime, local Git hosting, workflow automation, toolchains, sandboxed execution and secure device sharing. SAEQE already defines Core, Knowledge, Governance and NEXUS boundaries, including scoped memory, high-autonomy bounded missions and explicit approval for consequential side effects.

A browser-only HTML file cannot install system packages, create arbitrary directories, launch persistent daemons or safely execute host commands. A separate host runtime is required.

## Options considered

1. Browser-only application — portable preview, but cannot provide required host capabilities.
2. One monolithic privileged daemon — simpler initial wiring, but excessive blast radius and difficult policy enforcement.
3. Browser experience + minimal supervisor + authenticated local gateway + isolated capability runners — more components, but clearer trust boundaries and least-privilege control.

## Proposed decision

Adopt option 3. DATOM is a capability domain within SAEQE, not a second product identity. SAEQE Core owns identity, authorization, consent and canonical audit; Knowledge owns canonical context; Governance owns policy; NEXUS owns agent and mission lifecycle; DATOM owns local host discovery, workspaces, Git, toolchain adapters, workflow execution integration and device federation.

Use local-only networking by default. LAN access requires explicit device pairing, TLS, per-device scope grants and revocation. External publishing, public sharing, destructive changes, credential operations and permission grants require action-specific human approval. Routine low-risk reversible operations may be automated within an approved workspace and budget.

Desktop is the first full host target. Android is a separate host implementation with storage and lifecycle constraints. iOS builds require supported Apple infrastructure.

## Consequences

- The existing static HTML remains a preview and must not be represented as an installer.
- Host installation, gateway, runner and adapters require separate executable implementation and platform tests.
- DATOM reuses SAEQE contracts rather than duplicating memory, identity, agent or policy services.
- Commercial distribution requires license review, SBOM, supply-chain controls, privacy documentation and security testing.
- RUG/RIG terms and whether "MPC" means MCP remain unresolved; no unverified dependency is assumed.

## Evidence and approval

This ADR is proposed. The owner has requested the capability and authorized repository work, but this record does not claim that the architecture is ratified, production-ready or deployed. Approval and implementation status must be updated with evidence.
