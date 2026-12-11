# SAEQE

![SAEQE exploratory mark](assets/brand/saeqe-mark-concept.svg)

**SAEQE — Human–AI Growth & Continuity Ecosystem**  
*A working descriptive phrase; not a ratified legal or acronym expansion.*

SAEQE is the single chosen identity, product and platform for the integrated human–AI ecosystem. It unifies continuity, knowledge, agent/persona runtime, orchestration, tools, channels, execution and governance under one roadmap and control plane.

> **Current milestone:** M1 — integrated architecture and first local Memory & Continuity vertical slice.  
> **Implementation status:** architecture, documentation, concept assets and a local SQLite memory library; no production service or multi-user runtime is claimed.

## DATOM — Local-First Workspace

DATOM is the local workspace, repository, toolchain and workflow-execution capability within SAEQE. It uses a browser experience backed by a separately installed, least-privilege host runtime; the static UI is a preview, not an installer or server. See [DATOM architecture](docs/03-architecture/DATOM_LOCAL_WORKSPACE_ARCHITECTURE.md), [security model](docs/03-architecture/DATOM_SECURITY_MODEL.md), [delivery roadmap](docs/07-delivery/DATOM_ROADMAP.md), and [UI prototype](apps/datom/web/index.html).

## Start here

- [SAEQE-ADR-006 — DATOM Local-First Workspace](docs/08-decisions/SAEQE-ADR-006-datom-local-first-workspace.md)

1. [Project Charter](docs/01-foundation/PROJECT_CHARTER.md)
2. [Project Control Center](docs/02-governance/PROJECT_CONTROL_CENTER.md)
3. [Active Context Snapshot](docs/02-governance/ACTIVE_CONTEXT.md)
4. [Canonical Task Register](docs/02-governance/TASK_REGISTER.md)
5. [Roadmap](docs/07-delivery/ROADMAP.md)
6. [Decision Log](docs/01-foundation/DECISION_LOG.md)
7. [SAEQE-ADR-001 — Unified Identity & Platform](docs/08-decisions/SAEQE-ADR-001-unified-identity-platform.md)
8. [SAEQE-ADR-003 — Semantic Naming and Knowledge Architecture](docs/08-decisions/SAEQE-ADR-003-semantic-naming-and-knowledge-architecture.md)
9. [SAEQE-ADR-004 — Memory & Continuity Integration](docs/08-decisions/SAEQE-ADR-004-memory-continuity-integration.md)
10. [SAEQE Memory & Continuity Architecture](docs/03-architecture/SAEQE_MEMORY_CONTINUITY_ARCHITECTURE.md)
11. [Memory Record JSON Schema v1.0](docs/03-architecture/schemas/memory-record-1.0.schema.json)
12. [Integrated Platform Architecture](docs/03-architecture/ARCHITECTURE.md)
13. [Engineering Naming Standard](docs/03-architecture/ENGINEERING_NAMING_STANDARD.md)
14. [Identity Framework](docs/01-foundation/IDENTITY_FRAMEWORK.md)
15. [Persona and Character Bible](docs/01-foundation/PERSONA_AND_CHARACTER_BIBLE.md)
16. [Lightning Entity Identity System](docs/04-brand/LIGHTNING_ENTITY_IDENTITY.md)
17. [Character Catalog](docs/04-brand/CHARACTER_CATALOG.md)
18. [Voice and Thunder Sound Design](docs/04-brand/VOICE_SOUND_DESIGN.md)
19. [Entity Visual State System](docs/04-brand/ENTITY_STATE_SYSTEM.md)
20. [Voice Proof of Concept](docs/04-brand/VOICE_PROOF_OF_CONCEPT.md)
21. [Entity Runtime Contract v1.0](docs/03-architecture/ENTITY_RUNTIME_CONTRACT.md)
22. [Entity Envelope JSON Schema v1.0](docs/03-architecture/schemas/entity-envelope-1.0.schema.json)
23. [Brand Asset Manifest](docs/04-brand/ASSET_MANIFEST.md)
24. [Governance Policy](docs/01-foundation/GOVERNANCE.md)
25. [Context Continuity Protocol](docs/02-governance/CONTEXT_CONTINUITY_PROTOCOL.md)
26. [Product Requirements](docs/03-architecture/PRODUCT_REQUIREMENTS_v0.1.md)
27. [Data Model](docs/03-architecture/DATA_MODEL.md)
28. [API Contracts](docs/03-architecture/API_CONTRACTS.md)
29. [Security and Privacy Threat Model](docs/03-architecture/SECURITY_PRIVACY_THREAT_MODEL.md)
30. [Brand Strategy](docs/04-brand/BRAND_STRATEGY.md)
31. [Design System](docs/04-brand/DESIGN_SYSTEM.md)
32. [Business Model](docs/05-business/BUSINESS_MODEL.md)
33. [Research and Validation Plan](docs/05-business/RESEARCH_AND_VALIDATION_PLAN.md)
34. [Knowledge Model](docs/06-knowledge/KNOWLEDGE_MODEL.md)
35. [Glossary](docs/06-knowledge/GLOSSARY.md)
36. [Manifesto and Philosophy](docs/01-foundation/MANIFESTO.md)
37. [AI Agent Instructions](AGENTS.md)
38. [Contribution Guide](CONTRIBUTING.md)
39. [System-of-Systems Engineering Baseline](docs/09-system-of-systems/README.md)
40. [Semantic Architecture and Knowledge Navigation](docs/10-semantic-architecture/README.md)
41. [Engineering Standards Library — addressing, packaging and ASD-STE100](docs/11-engineering-standards/README.md)
42. [NEXUS Platform Runtime Baseline](docs/03-architecture/NEXUS_PLATFORM_BASELINE.md)
43. [SAEQE-ADR-005 — NEXUS Platform Boundary](docs/08-decisions/SAEQE-ADR-005-nexus-platform-boundary.md)
44. [NEXUS Conversation-Source Migration Ledger](docs/07-delivery/NEXUS_CONVERSATION_SOURCE_MIGRATION_LEDGER.md)
45. [Authenticated Memory API Runtime](docs/03-architecture/AUTHENTICATED_MEMORY_API.md)
46. [Encrypted Backup and Restore Baseline](docs/03-architecture/ENCRYPTED_BACKUP_RESTORE.md)
47. [Data Retention and Backup-Aware Deletion](docs/03-architecture/DATA_RETENTION_AND_BACKUP_DELETION.md)
48. [NEXUS Runtime Implementation](docs/03-architecture/NEXUS_RUNTIME_IMPLEMENTATION.md)
49. [Monorepo Migration Charter and Register](docs/14-monorepo-migration/SAEQE-MIG-001-MONOREPO-MIGRATION-CHARTER.md)
50. [Repository Collection and Transfer Guide](docs/14-monorepo-migration/SAEQE-MIG-002-REPOSITORY-COLLECTION-GUIDE.md)
51. [Monorepo Migration Register](docs/14-monorepo-migration/REGISTRY.md)
49. [Local Self-Hosted Runtime Quickstart](docs/07-delivery/LOCAL_SELF_HOSTED_QUICKSTART.md)
50. [Entity Presentation Runtime](docs/03-architecture/ENTITY_RUNTIME_IMPLEMENTATION.md)
51. [Icon and Motion Asset Review](docs/04-brand/ICON_MOTION_ASSET_REVIEW.md)

## Unified product domains

- **SAEQE Core:** human identity, workspaces, projects, consent, canonical context and memory.
- **SAEQE Knowledge:** ingestion, typed ContextItems, Memory & Continuity, retrieval, provenance, knowledge graph, correction, export and deletion.
- **SAEQE Agents:** agent/persona identity, sessions, interaction state and bounded execution.
- **SAEQE Orchestration:** model/provider adapters, tools, plugins, workflows, budgets and capability registry.
- **SAEQE Experience:** unified workspace, chat, task/timeline views and channel adapters.
- **SAEQE Governance:** policy, approval, privacy, security, audit and data lifecycle.

These are modular domains inside one SAEQE product—not separate brands or unrestricted shared databases.

## Semantic architecture

SAEQE uses a controlled Persian–Latin–English vocabulary: JARYAN/Flow, RISMAN/Threadline, NAKH/Thread, MADAR/Circuit, QATRE/Knowledge Drop, KOLAF/Skein, ZANJIREH/Chain, MAKHZAN/Repository, MANBA/Source, KAAVAAK/Scout, SHEED/Sunlight and SAEQE/Lightning. Each term has a defined engineering meaning and boundary in the [Controlled Semantic Lexicon](docs/10-semantic-architecture/CONTROLLED_LEXICON.md).

The portfolio is navigated as a forest of independently governed system trees, cross-linked by a typed graph and ordered chains. This is a target information architecture, not a claim that a graph runtime is deployed.

## System-of-Systems integration baseline

The approved target is a single SAEQE monorepo. Existing constituent repositories are transitional source records; their code and history are imported into bounded project directories only after rights, security, dependency and recovery checks. See the Monorepo Migration Charter. Repository consolidation does not authorize unrestricted shared databases or merged project lifecycles.

## Canonical creative law

All SAEQE characters are non-human lightning / thunderstorm / electrical-discharge entities. No human or humanoid visual identity. Their identities come from discharge topology, plasma form, light, pulse, motion and acoustic signature. Speech remains natural and intelligible with electrical/thunder sound design.

## Governance and migration boundaries

- SAEQE is the chosen product identity and governance authority for this repository.
- Historical names remain provenance metadata during migration.
- Registered metaphors may identify product/capability concepts; functional technical identifiers remain explicit.
- Historical branches are not merged wholesale into product code. Accepted source histories are imported with history-preserving Git operations into bounded project paths, after review and with an auditable migration ledger.
- Integration does not authorize secrets, private chat exports, personal data or unlicensed assets in Git.
- Preserve provenance, bounded contexts, least privilege, human approvals and audit.
- Never invent approvals, implementation status, test results or external capabilities.
- The repository is the durable source of truth for approved project knowledge.

## Quality and delivery

Pull requests must meet the Project Control Center quality gates. GitHub Actions runs the Python memory-store tests and validates local Markdown links, SVG XML, JSON Schema contracts, engineering-document IDs and the package manifest example. No task is DONE until its acceptance criteria and evidence are recorded in the Task Register.

## Repository map

```text
.
├── .github/
├── assets/
├── src/saeqe_memory/
├── tests/
└── docs/
    ├── 01-foundation/
    ├── 02-governance/
    ├── 03-architecture/
    ├── 04-brand/
    ├── 05-business/
    ├── 06-knowledge/
    ├── 07-delivery/
    ├── 08-decisions/
    ├── 09-system-of-systems/
    ├── 10-semantic-architecture/
    │   ├── registry/
    │   └── README.md
    └── 11-engineering-standards/
        └── README.md
```

## License

No license has been selected. Do not assume permission to reuse, redistribute or commercially exploit repository materials.
