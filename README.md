# SAEQE

![SAEQE exploratory mark](assets/brand/saeqe-mark-concept.svg)

**Human–AI Growth & Continuity Ecosystem**  
*A working description — not a ratified legal or acronym expansion.*

SAEQE is an independent initiative exploring how people and AI systems can collaborate continuously rather than through fragmented, disposable conversations. Its proposed scope includes cognitive identity, context and memory continuity, learning, coaching, mentoring, planning, execution, evaluation, and governance.

> **Status:** Foundation / v0.1.2  
> **Decision status:** Working baseline. Product positioning, final acronym expansion, audience, business model, visual identity, and technical deployment choices remain subject to explicit approval.

## Start here

1. [Project Charter](docs/01-foundation/PROJECT_CHARTER.md)
2. [Manifesto and Philosophy](docs/01-foundation/MANIFESTO.md)
3. [Identity Framework](docs/01-foundation/IDENTITY_FRAMEWORK.md)
4. [AI Interaction Roles and Behavioral Requirements](docs/01-foundation/PERSONA_AND_CHARACTER_BIBLE.md)
5. [Governance and Decision Policy](docs/01-foundation/GOVERNANCE.md)
6. [Active Context Snapshot](docs/02-governance/ACTIVE_CONTEXT.md)
7. [Decision Log](docs/01-foundation/DECISION_LOG.md)
8. [Context Continuity Protocol](docs/02-governance/CONTEXT_CONTINUITY_PROTOCOL.md)
9. [Context Packet Template](docs/02-governance/CONTEXT_PACKET_TEMPLATE.md)
10. [Decision Record Template](docs/02-governance/DECISION_RECORD_TEMPLATE.md)
11. [AI Agent Instructions](AGENTS.md)
12. [Contribution Guide](CONTRIBUTING.md)
13. [Engineering Naming and Documentation Standard](docs/03-architecture/SAEQE_ENGINEERING_NAMING_AND_DOCUMENTATION_STANDARD.md)
14. [Architecture Overview](docs/03-architecture/ARCHITECTURE.md)
15. [Product Requirements](docs/03-architecture/PRODUCT_REQUIREMENTS_v0.1.md)
16. [Data Model](docs/03-architecture/DATA_MODEL.md)
17. [API Contracts](docs/03-architecture/API_CONTRACTS.md)
18. [Security and Privacy Threat Model](docs/03-architecture/SECURITY_PRIVACY_THREAT_MODEL.md)
19. [ADR 0001 — MVP Boundary](docs/03-architecture/ADR/0001-mvp-boundary.md)
20. [Brand Strategy](docs/04-brand/BRAND_STRATEGY.md)
21. [Design System](docs/04-brand/DESIGN_SYSTEM.md)
22. [Business Model](docs/05-business/BUSINESS_MODEL.md)
23. [Research and Validation Plan](docs/05-business/RESEARCH_AND_VALIDATION_PLAN.md)
24. [Knowledge Model](docs/06-knowledge/KNOWLEDGE_MODEL.md)
25. [Glossary](docs/06-knowledge/GLOSSARY.md)
26. [Roadmap](docs/07-delivery/ROADMAP.md)

## Non-negotiable project boundaries

- SAEQE is a separate project. Do not merge its scope, roadmap, files, or decisions with another initiative without an explicit integration decision.
- SAEQE is the sole canonical root namespace for project-owned names and identifiers.
- Every project-owned element must be named by its function, responsibility, or technical type. Decorative, metaphorical, vague, and non-engineering labels are not acceptable as official names.
- These naming and documentation rules apply equally to every human contributor and AI agent. No contributor may create an exception unilaterally.
- Never invent project facts, approvals, implementation status, test results, user preferences, or external capabilities.
- Distinguish CONFIRMED, PROPOSED, ASSUMPTION, UNKNOWN, BLOCKED, and SUPERSEDED.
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
│   └── 07-delivery/
├── assets/
│   ├── brand/
│   └── diagrams/
└── .github/
    └── ISSUE_TEMPLATE/
```

## Current baseline

**0.1.2 — Foundation documentation.** Establishes project boundaries, initial working definition, governance, context-continuity rules, architecture direction, business hypotheses, and a staged roadmap. It is not a production software release.

## Contributing

Read AGENTS.md, Governance, and the Engineering Naming and Documentation Standard before making changes. Every material change must identify its rationale, evidence, status, owner, and impact on existing decisions.

## License

No license has been selected. Unless and until a license is added, do not assume permission to reuse, redistribute, or commercially exploit repository materials.
