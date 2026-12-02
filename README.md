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
8. [SAEQE-ADR-002 — Memory & Continuity Integration](docs/08-decisions/SAEQE-ADR-002-mkp-memory-continuity-integration.md)
9. [Integrated Platform Architecture](docs/03-architecture/ARCHITECTURE.md)
10. [SAEQE Memory & Continuity Architecture](docs/03-architecture/SAEQE_MEMORY_CONTINUITY_ARCHITECTURE.md)
11. [Memory Record JSON Schema v1.0 — proposed](docs/03-architecture/schemas/memory-record-1.0.schema.json)
12. [Engineering Naming Standard — proposed](docs/03-architecture/ENGINEERING_NAMING_STANDARD.md)
13. [Identity Framework](docs/01-foundation/IDENTITY_FRAMEWORK.md)
14. [Persona and Character Bible](docs/01-foundation/PERSONA_AND_CHARACTER_BIBLE.md)
15. [Lightning Entity Identity System](docs/04-brand/LIGHTNING_ENTITY_IDENTITY.md)
16. [Character Catalog](docs/04-brand/CHARACTER_CATALOG.md)
17. [Voice and Thunder Sound Design](docs/04-brand/VOICE_SOUND_DESIGN.md)
18. [Entity Visual State System](docs/04-brand/ENTITY_STATE_SYSTEM.md)
19. [Voice Proof of Concept](docs/04-brand/VOICE_PROOF_OF_CONCEPT.md)
20. [Entity Runtime Contract v1.0](docs/03-architecture/ENTITY_RUNTIME_CONTRACT.md)
21. [Entity Envelope JSON Schema v1.0](docs/03-architecture/schemas/entity-envelope-1.0.schema.json)
22. [Brand Asset Manifest](docs/04-brand/ASSET_MANIFEST.md)
23. [Lightning Entity Atlas — SVG](assets/brand/characters/saeqe-lightning-atlas.svg)
24. [World Poster — SVG](assets/brand/posters/saeqe-lightning-world-poster.svg)
25. [Governance Policy](docs/01-foundation/GOVERNANCE.md)
26. [Context Continuity Protocol](docs/02-governance/CONTEXT_CONTINUITY_PROTOCOL.md)
27. [Product Requirements](docs/03-architecture/PRODUCT_REQUIREMENTS_v0.1.md)
28. [Data Model](docs/03-architecture/DATA_MODEL.md)
29. [API Contracts](docs/03-architecture/API_CONTRACTS.md)
30. [Security and Privacy Threat Model](docs/03-architecture/SECURITY_PRIVACY_THREAT_MODEL.md)
31. [Brand Strategy](docs/04-brand/BRAND_STRATEGY.md)
32. [Design System](docs/04-brand/DESIGN_SYSTEM.md)
33. [Business Model](docs/05-business/BUSINESS_MODEL.md)
34. [Research and Validation Plan](docs/05-business/RESEARCH_AND_VALIDATION_PLAN.md)
35. [Knowledge Model](docs/06-knowledge/KNOWLEDGE_MODEL.md)
36. [Glossary](docs/06-knowledge/GLOSSARY.md)
37. [Manifesto and Philosophy](docs/01-foundation/MANIFESTO.md)
38. [AI Agent Instructions](AGENTS.md)
39. [Contribution Guide](CONTRIBUTING.md)

## Unified product domains

- **SAEQE Core:** human identity, workspaces, projects, consent, canonical context and user-controlled global memory.
- **SAEQE Knowledge:** ingestion, typed context/memory records, retrieval, provenance, knowledge graph, correction, export and deletion.
- **SAEQE Agents:** agent/persona identity, sessions, interaction state, context packets and bounded execution (capabilities previously explored under NEXUS).
- **SAEQE Orchestration:** model/provider adapters, tools, plugins, workflows, budgets and capability registry.
- **SAEQE Experience:** unified workspace, chat, task/timeline views and memory inspection/correction surfaces.
- **SAEQE Governance:** policy, approval, privacy, security, audit, retention and data lifecycle.

Memory & Continuity is a cross-domain capability, not a separate product or database. It uses four logical scopes (global, workspace/project, session, and knowledge/evidence) under shared provenance, policy and lifecycle controls. See [SAEQE-ADR-002](docs/08-decisions/SAEQE-ADR-002-mkp-memory-continuity-integration.md) and the [Memory & Continuity Architecture](docs/03-architecture/SAEQE_MEMORY_CONTINUITY_ARCHITECTURE.md).

These are modular domains inside one SAEQE product—not separate brands or unrestricted shared databases. See [SAEQE-ADR-001](docs/08-decisions/SAEQE-ADR-001-unified-identity-platform.md).

## Canonical creative law

All SAEQE characters are non-human lightning / thunderstorm / electrical-discharge entities. No human or humanoid visual identity. Their identities come from discharge topology, plasma form, light, pulse, motion and acoustic signature. Speech remains natural and intelligible with electrical/thunder sound design. The roster and character roles remain subject to the separate creative ratification record.

## Governance and migration boundaries

- SAEQE is the sole chosen product identity and governance authority.
- NEXUS is integrated as capability domains; historical NEXUS terminology is retained only for provenance and migration records.
- MKP is design provenance for SAEQE Memory & Continuity, not a second product or repository.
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
    └── 08-decisions/
```

## License

No license has been selected. Do not assume permission to reuse, redistribute or commercially exploit repository materials.
