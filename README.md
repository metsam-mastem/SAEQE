# SAEQE

![SAEQE exploratory mark](assets/brand/saeqe-mark-concept.svg)

**Human–AI Growth & Continuity Ecosystem**  
*A working definition — not yet a ratified legal or acronym expansion.*

SAEQE is an integrated, modular platform for continuous human–AI work. It combines user-controlled identity, consent, context and memory continuity, learning and execution capabilities, multi-model orchestration, and governance. **NEXUS is the platform's agent/persona runtime domain**, operating through SAEQE-owned contracts, policy and audit controls.

> **Status:** Foundation / integrated platform direction (0.2.0)  
> **Decision status:** SAEQE–NEXUS platform relationship approved by the project owner on 2026-12-02. Detailed contracts, implementation, integrations and release readiness remain pending.

## Start here

1. [Project Charter](docs/01-foundation/PROJECT_CHARTER.md)
2. [Manifesto and Philosophy](docs/01-foundation/MANIFESTO.md)
3. [Governance and Decision Policy](docs/01-foundation/GOVERNANCE.md)
4. [Context Continuity Protocol](docs/02-governance/CONTEXT_CONTINUITY_PROTOCOL.md)
5. [AI Agent Instructions](AGENTS.md)
6. [Integrated Platform Architecture](docs/03-architecture/ARCHITECTURE.md)
7. [SAEQE–NEXUS Integration Decision](docs/08-decisions/SAEQE_NEXUS_PLATFORM_INTEGRATION.md)
8. [Brand Strategy](docs/04-brand/BRAND_STRATEGY.md)
9. [Design System](docs/04-brand/DESIGN_SYSTEM.md)
10. [Business Model](docs/05-business/BUSINESS_MODEL.md)
11. [Glossary](docs/06-knowledge/GLOSSARY.md)
12. [Roadmap](docs/07-delivery/ROADMAP.md)

## Platform ownership at a glance

- **SAEQE Platform/Core:** human identity, workspace/project scope, consent, canonical context and memory, orchestration, provider/tool adapters, capability registry, policy, approvals, audit and data lifecycle.
- **NEXUS Domain:** AI agent identity/persona, disclosure, sessions, interaction and execution state, and channel adapter implementations under SAEQE policy.
- **Shared rule:** modular bounded contexts and versioned contracts; no unrestricted shared memory, direct cross-domain database coupling, or autonomous privilege escalation.

## Non-negotiable project boundaries

- SAEQE and NEXUS are integrated only within the scope of SAEQE-ADR-001. The decision does not authorize unreviewed copying of another repository, credentials, assets or personal data.
- Other projects remain separate unless their own explicit integration record is approved.
- Never invent project facts, approvals, implementation status, test results, user preferences, or external capabilities.
- Distinguish **CONFIRMED**, **PROPOSED**, **ASSUMPTION**, **UNKNOWN**, **BLOCKED**, and **SUPERSEDED**.
- The repository is the durable source of truth for ratified project knowledge. Chat messages are inputs, not authoritative project records until decisions are captured here.
- Preserve decision history. Amend through versioned records; do not silently rewrite history.
- Prefer small, testable, reversible increments and evidence-backed delivery.
- Do not commit secrets, personal data, private conversation exports, access tokens, or credentials.

## Repository map

```text
.
├── README.md
├── AGENTS.md
├── CHANGELOG.md
├── docs/
│   ├── 01-foundation/
│   ├── 02-governance/
│   ├── 03-architecture/
│   ├── 04-brand/
│   ├── 05-business/
│   ├── 06-knowledge/
│   ├── 07-delivery/
│   └── 08-decisions/
├── assets/
│   ├── brand/
│   └── diagrams/
└── .github/
    └── ISSUE_TEMPLATE/
```

## Current baseline

**0.2.0 — Integrated platform direction.** Captures the approved SAEQE–NEXUS relationship and documents domain ownership, data boundaries, autonomy, governance and a narrow vertical-slice roadmap. This is still a documentation/architecture baseline, not a production software release.

## Contributing

Read [AGENTS.md](AGENTS.md), [Governance](docs/01-foundation/GOVERNANCE.md), and [SAEQE-ADR-001](docs/08-decisions/SAEQE_NEXUS_PLATFORM_INTEGRATION.md) before making changes. Every material change must identify its rationale, evidence, status, owner, and impact on existing decisions.

## License

No license has been selected. Unless and until a license is added, do not assume permission to reuse, redistribute, or commercially exploit repository materials.
