# Knowledge Forest, Trees, Graph and Evidence Model

**Document ID:** SAEQE-DOC-KGM-0001  
**Version:** 0.1.0  
**Status:** PROPOSED KNOWLEDGE ARCHITECTURE BASELINE

## 1. Four complementary representations

| Representation | Purpose | Structure |
|---|---|---|
| Forest | Portfolio/system-of-systems map | Multiple independently governed system trees |
| Tree | Hierarchical classification and navigation | Parent-child taxonomy |
| Graph | Cross-cutting relationships and inference | Typed nodes and edges |
| Chain | Ordered sequence and traceability | Directed predecessor/successor path |

No single representation replaces the others. A tree is good for navigation; a graph is required for cross-links; a chain preserves order; a forest preserves independent ownership.

## 2. Forest model

The SAEQE forest is a federated portfolio view. Each constituent repository is a separately rooted tree with its own authority, lifecycle and release history. SAEQE maintains the cross-tree map and interface contracts. A repository must never be treated as a folder or subordinate branch of another repository merely because it appears in the same forest.

## 3. Tree model

Recommended hierarchy:

```text
SAEQE_FOREST
├── GOVERNANCE_TREE
│   ├── identity
│   ├── decisions
│   ├── policies
│   └── integration-contracts
├── FLOW_TREE (JARYAN)
│   ├── intake
│   ├── interpret
│   ├── decide
│   ├── execute
│   ├── verify
│   └── learn
├── KNOWLEDGE_TREES
│   ├── EKTA_ENGINEERING
│   ├── KAAVAAK_AEROSPACE
│   ├── GTC_DEVICE_REPAIR
│   ├── HAA-D-3_INCIDENT_LEARNING
│   └── CORE-ON_BOUNDED_RESEARCH
├── DISCOVERY_TREE (KAVAK)
│   ├── scout
│   ├── capture-source
│   ├── qualify
│   └── register
├── ILLUMINATION_TREE (SHEED)
│   ├── explain
│   ├── visualise
│   ├── map
│   └── observe
└── PRODUCTION_TREES
    ├── software
    ├── hardware
    ├── spatial
    └── media
```

This is a target taxonomy, not evidence that every branch is implemented.


## 3A. Federated semantic graph — reference projection

```mermaid
flowchart TD
    FOREST["SAEQE FOREST<br/>Federated system landscape"]
    SAEQE["SAEQE / صاعقه<br/>Continuity, memory, governance"]
    JARYAN["JARYAN / جریان<br/>Flow orchestration"]
    MADAR["MADAR / مدار<br/>Bounded circuit or subgraph"]
    KAVAAK["KAAVAAK / کاوک<br/>Scout and source discovery"]
    MANBA["MANBA / منبع<br/>Authoritative source"]
    QATRE["QATRE / قطره<br/>Atomic evidence or knowledge"]
    KOLAF["KOLAF / کلاف<br/>Curated bundle"]
    MAKHZAN["MAKHZAN / مخزن<br/>Governed repository"]
    ZANJIREH["ZANJIREH / زنجیره<br/>Ordered event/evidence chain"]
    RISMAN["RISMAN / ریسمان<br/>Continuity threadline"]
    NAKH["NAKH / نخ<br/>Atomic typed relation"]
    SHEED["SHEED / شید<br/>Sunlight, radiance, insight"]
    EKTA["EKTA<br/>General engineering atlas"]
    AERO["KAAVAAK ATLAS<br/>Aerospace knowledge"]
    GTC["GTC<br/>Device and repair knowledge"]
    HAA["HAA-D-3<br/>Accident and incident learning"]
    SSG["SSG / Repository 4<br/>Symbolic graph model"]

    FOREST --> SAEQE
    SAEQE --> JARYAN
    JARYAN --> MADAR
    KAVAAK --> MANBA
    MANBA --> QATRE
    QATRE --> KOLAF
    KOLAF --> MAKHZAN
    QATRE --> ZANJIREH
    ZANJIREH --> RISMAN
    QATRE -. typed relation .-> NAKH
    MADAR -. bounded topology .-> NAKH
    SAEQE --> MAKHZAN
    SAEQE --> SHEED
    SHEED --> EKTA
    SHEED --> AERO
    SHEED --> GTC
    SHEED --> HAA
    SSG -. semantic projection .-> FOREST
```

**Interpretation:** arrows represent candidate data/coordination relationships, not deployed integrations. Solid lines are conceptual data/flow paths; dotted lines are typed semantic or projection relationships. Every real connection requires a versioned contract, owner, provenance, access policy and verification evidence.

## 4. Typed graph model

Minimum node classes:
- System, Repository, Capability, Service, Agent, Worker, Interface, Contract.
- Source, Claim, Qatre (atomic knowledge/evidence item), Document, Dataset, Decision.
- Requirement, ConfigurationItem, TestCase, TestRun, EvidenceRecord, Release.
- Incident, Hazard, Cause, Control, CorrectiveAction.

Minimum edge classes:
- CONTAINS, OWNS, PROVIDES, CONSUMES, DEPENDS_ON, CONNECTS_TO.
- DERIVED_FROM, SUPPORTED_BY, CONTRADICTS, SUPERSEDES, REFERENCES.
- SATISFIES, IMPLEMENTS, VERIFIED_BY, VALIDATED_BY, RELEASED_AS.
- PRECEDES, CAUSED_BY, CONTRIBUTES_TO, MITIGATED_BY, CORRECTED_BY.

Every edge must have a type, source and target IDs, provenance, creation time, author/agent, confidence or epistemic status where applicable, and lifecycle status.

## 5. Atomic knowledge and evidence semantics

A **QATRE** is an atomic typed record, not a loose paragraph. Minimum fields:

- `id`, `record_type`, `title`, `statement`
- `source_refs[]`, `created_at`, `valid_time`, `captured_by`
- `epistemic_status`: CONFIRMED | PROPOSED | ASSUMPTION | UNKNOWN | DISPUTED | SUPERSEDED
- `lifecycle_status`: DRAFT | ACTIVE | REVIEW_REQUIRED | RETIRED
- `scope_id`, `owner_id`, `classification`, `tags[]`
- `relations[]`, `supersedes[]`, `content_hash`

A source record (MANBA) stores origin metadata, publisher/creator, canonical URI or repository path, access date, license/rights, integrity hash and source quality. The QATRE points to the source; it does not impersonate the source.

## 6. Thread, threadline, skein and chain

- NAKH: atomic typed edge or one minimal trace relation.
- RISMAN: persistent continuity thread across events, sessions or project contexts.
- KOLAF: named, versioned collection of related threads and QATRE records.
- ZANJIREH: ordered event/evidence/dependency chain with sequence numbers and integrity references.
- MADAR: bounded subgraph or execution circuit with declared inputs, outputs, policy and completion conditions.
- JARYAN: orchestrates movement between states/circuits and records transition evidence.

## 7. Integrity and provenance

No claim enters CONFIRMED solely because an agent generated it, a source was discovered, or a graph edge exists. Evidence must be inspectable and source-linked. Preserve contradictions and supersession history. A graph projection must be reproducible from canonical records; diagrams are views, not the source of truth.

## 8. Knowledge quality controls

- No orphan QATRE without an owner and source/provenance rationale.
- No active edge to a missing node.
- No duplicate canonical IDs.
- No cyclic dependency in an acyclic chain.
- No silent overwriting of superseded claims.
- No inference across restricted domains without an explicit policy and evidence.
- Every generated view records the source snapshot/version used.
