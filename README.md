# SAEQE

![SAEQE exploratory mark](assets/brand/saeqe-mark-concept.svg)

**SAEQE — Human–AI Growth & Continuity Ecosystem**  
*A working descriptive phrase; not a ratified legal or acronym expansion.*

SAEQE is the single chosen identity, product and platform for the integrated human–AI ecosystem. It unifies continuity, knowledge, agent/persona runtime, orchestration, tools, channels, execution and governance under one roadmap and control plane.

> **Current milestone:** M0 — project foundation and integrated platform direction.  
> **Implementation status:** architecture, documentation and concept assets; no production runtime is claimed.

## Start here
1. [Project Charter](docs/01-foundation/PROJECT_CHARTER.md)
2. [Project Control Center](docs/02-governance/PROJECT_CONTROL_CENTER.md)
3. [Active Context Snapshot](docs/02-governance/ACTIVE_CONTEXT.md)
4. [Canonical Task Register](docs/02-governance/TASK_REGISTER.md)
5. [Roadmap](docs/07-delivery/ROADMAP.md)
6. [Decision Log](docs/01-foundation/DECISION_LOG.md)
7. [SAEQE-ADR-001 — Unified Identity & Platform](docs/08-decisions/SAEQE-ADR-001-unified-identity-platform.md)
8. [Integrated Platform Architecture](docs/03-architecture/ARCHITECTURE.md)
9. [Engineering Naming Standard — approved baseline](docs/03-architecture/ENGINEERING_NAMING_STANDARD.md)
10. [Identity Framework](docs/01-foundation/IDENTITY_FRAMEWORK.md)
11. [Persona and Character Bible](docs/01-foundation/PERSONA_AND_CHARACTER_BIBLE.md)
12. [Lightning Entity Identity System](docs/04-brand/LIGHTNING_ENTITY_IDENTITY.md)
13. [Character Catalog](docs/04-brand/CHARACTER_CATALOG.md)
14. [Voice and Thunder Sound Design](docs/04-brand/VOICE_SOUND_DESIGN.md)
15. [Entity Visual State System](docs/04-brand/ENTITY_STATE_SYSTEM.md)
16. [Voice Proof of Concept](docs/04-brand/VOICE_PROOF_OF_CONCEPT.md)
17. [Entity Runtime Contract v1.0](docs/03-architecture/ENTITY_RUNTIME_CONTRACT.md)
18. [Entity Envelope JSON Schema v1.0](docs/03-architecture/schemas/entity-envelope-1.0.schema.json)
19. [Brand Asset Manifest](docs/04-brand/ASSET_MANIFEST.md)
20. [Lightning Entity Atlas — SVG](assets/brand/characters/saeqe-lightning-atlas.svg)
21. [World Poster — SVG](assets/brand/posters/saeqe-lightning-world-poster.svg)
22. [Governance Policy](docs/01-foundation/GOVERNANCE.md)
23. [Context Continuity Protocol](docs/02-governance/CONTEXT_CONTINUITY_PROTOCOL.md)
24. [Product Requirements](docs/03-architecture/PRODUCT_REQUIREMENTS_v0.1.md)
25. [Data Model](docs/03-architecture/DATA_MODEL.md)
26. [API Contracts](docs/03-architecture/API_CONTRACTS.md)
27. [Security and Privacy Threat Model](docs/03-architecture/SECURITY_PRIVACY_THREAT_MODEL.md)
28. [Brand Strategy](docs/04-brand/BRAND_STRATEGY.md)
29. [Design System](docs/04-brand/DESIGN_SYSTEM.md)
30. [Business Model](docs/05-business/BUSINESS_MODEL.md)
31. [Research and Validation Plan](docs/05-business/RESEARCH_AND_VALIDATION_PLAN.md)
32. [Knowledge Model](docs/06-knowledge/KNOWLEDGE_MODEL.md)
33. [Glossary](docs/06-knowledge/GLOSSARY.md)
34. [Manifesto and Philosophy](docs/01-foundation/MANIFESTO.md)
35. [AI Agent Instructions](AGENTS.md)
36. [Contribution Guide](CONTRIBUTING.md)
37. [System-of-Systems Engineering Baseline](docs/09-system-of-systems/README.md)

## Unified product domains

- **SAEQE Core:** human identity, workspaces, projects, consent, canonical context and memory.
- **SAEQE Knowledge:** ingestion, retrieval, provenance, knowledge graph, correction, export and deletion.
- **SAEQE Agents:** agent/persona identity, sessions, interaction state and bounded execution (capabilities previously explored under NEXUS).
- **SAEQE Orchestration:** model/provider adapters, tools, plugins, workflows, budgets and capability registry.
- **SAEQE Experience:** unified workspace, chat, task/timeline views and channel adapters.
- **SAEQE Governance:** policy, approval, privacy, security, audit and data lifecycle.

These are modular domains inside one SAEQE product—not separate brands or unrestricted shared databases. See [SAEQE-ADR-001](docs/08-decisions/SAEQE-ADR-001-unified-identity-platform.md).

## System-of-Systems integration baseline

The cross-project integration architecture is governed by the [SAEQE System-of-Systems Engineering Baseline](docs/09-system-of-systems/README.md). Constituent repositories retain independent ownership, source-of-truth records and release lifecycles. Integration is contract-first; this does not authorize repository consolidation or unrestricted shared databases.

## Canonical creative law

All SAEQE characters are non-human lightning / thunderstorm / electrical-discharge entities. No human or humanoid visual identity. Their identities come from discharge topology, plasma form, light, pulse, motion and acoustic signature. Speech remains natural and intelligible with electrical/thunder sound design. The roster and character roles remain subject to the separate creative ratification record.

## Governance and migration boundaries

- SAEQE is the sole chosen product identity and governance authority.
- NEXUS is integrated as capability domains; historical NEXUS terminology is retained only for provenance and migration records.
- Historical branches are not merged wholesale. Accepted capabilities are inventoried and ported through fresh, reviewable pull requests.
- Integration does not authorize secrets, private chat exports, personal data or unlicensed assets in Git.
- Preserve provenance, bounded contexts, least privilege, human approvals and audit.
- Never invent approvals, implementation status, test results or external capabilities.
- The repository is the durable source of truth for approved project knowledge.

## Quality and delivery

Pull requests must meet the [Project Control Center](docs/02-governance/PROJECT_CONTROL_CENTER.md) quality gates. GitHub Actions validates local Markdown links and SVG XML. No task is DONE until its acceptance criteria and evidence are recorded in the [Task Register](docs/02-governance/TASK_REGISTER.md).

## Repository map

```text
.
├── README.md
├── AGENTS.md
├── CHANGELOG.md
├── .github/
├── assets/brand/
└── docs/
    ├── 01-foundation/
    ├── 02-governance/
    ├── 03-architecture/
    ├── 04-brand/
    ├── 05-business/
    ├── 06-knowledge/
    ├── 07-delivery/
    ├── 08-decisions/
    └── 09-system-of-systems/
```

## License

No license has been selected. Do not assume permission to reuse, redistribute or commercially exploit repository materials.
