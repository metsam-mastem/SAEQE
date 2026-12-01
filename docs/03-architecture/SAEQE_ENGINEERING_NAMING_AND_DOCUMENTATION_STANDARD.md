# SAEQE Engineering Naming and Documentation Standard

**Document ID:** SAEQE-DOC-STD-0001  
**Version:** 0.1.0  
**Status:** PROPOSED — owner-confirmed policy principles; technical dictionaries pending review  
**Owner:** SAEQE project owner  
**Date:** 2026-12-02

## 1. Purpose and authority

This standard establishes one controlled, technically meaningful naming and documentation system for SAEQE. Names must communicate function, engineering type, responsibility, or controlled classification.

The following principles are CONFIRMED by explicit project-owner instruction:
1. SAEQE is the sole canonical project name and root namespace.
2. Every project-owned element must be named by its actual function, purpose, responsibility, or technical type.
3. Ambiguous, decorative, metaphorical, personality-based, and non-engineering names must not be used as official identifiers or structural labels.
4. The rules apply equally to the owner, developers, contributors, reviewers, automated agents, and AI assistants.
5. No contributor or agent may create an exception, rename a controlled item, or bypass this standard unilaterally.

The identifier syntax, controlled vocabularies, and migration details below are PROPOSED pending review. The confirmed principles apply immediately. A deviation requires an explicit owner-approved revision to this standard, recorded in the Decision Log and version history.

## 2. Scope

Applies to systems, subsystems, software components, services, modules, packages, agents, workflows, datasets, interfaces, requirements, UI labels, documents, diagrams, repositories, directories, files, and generated artifacts.

Established third-party product names, standards titles, protocol names, and proper nouns may retain their established names when referenced accurately. This does not authorize new SAEQE sub-brands, codenames, or mascot identities.

## 3. Canonical namespace

SAEQE is the only canonical root namespace for project-owned identifiers. Do not create parallel project names, internal codenames, mascot identities, or named personas as substitutes for functional component names. Describe roles by actual function, such as Requirements Review Agent or Context Retrieval Service.

“Human–AI Growth & Continuity Ecosystem” remains a working descriptive phrase, not a formal expansion of the SAEQE acronym.

## 4. Naming principles

Every name must be:
- Functional: states what the item does or contains.
- Specific: distinguishes it from adjacent items.
- Stable: avoids temporary implementation details unless they are part of an interface contract.
- Consistent: follows controlled vocabulary and syntax.
- Traceable: links to requirements, ownership, versions, tests, and lifecycle status where applicable.
- Non-duplicative: does not create synonyms for an existing canonical item.
- Technology-neutral where appropriate.

Do not use names whose meaning depends on metaphor, personality, private context, unexplained abbreviations, or individual preference.

## 5. Proposed identifier classes

Identifiers are immutable once allocated and must never be recycled.

| Class | Syntax | Purpose |
|---|---|---|
| Document | SAEQE-DOC-TYPE-NNNN | Controlled document identity |
| Requirement | SAEQE-REQ-DOMAIN-NNNN | One uniquely testable requirement |
| Configuration item | SAEQE-CI-DOMAIN-NNNN | Controlled system/software/data item |
| Interface | SAEQE-IF-DOMAIN-NNNN | Interface identity |
| Data contract | SAEQE-DATA-DOMAIN-NNNN | Governed schema or data contract |
| API contract | SAEQE-API-DOMAIN-NNNN | API contract identity |
| Test | SAEQE-TST-DOMAIN-NNNN | Test case or procedure |
| Verification plan | SAEQE-VVP-NNNN | Verification and validation plan |
| Test report | SAEQE-TR-NNNN | Test execution and evidence |
| Architecture decision | SAEQE-ADR-NNNN | Architecture decision record |
| Project decision | SAEQE-DEC-NNNN | Decision log entry |
| Engineering change | SAEQE-ECR-NNNN | Engineering change request |

Examples: SAEQE-DOC-STD-0001 for this standard; SAEQE-DOC-SRS-0001 for a software requirements specification; SAEQE-REQ-SW-0001 for a software requirement.

## 6. Proposed document type vocabulary

| Code | Document type | Purpose |
|---|---|---|
| CHR | Project Charter | Mission, scope, authority, constraints |
| CONOPS | Concept of Operations | Operational context, actors, scenarios |
| STK | Stakeholder Requirements Specification | Stakeholder needs and constraints |
| SRD | System Requirements Document | System-level requirements |
| SRS | Software Requirements Specification | Software requirements |
| ARCH | Architecture Description | System/software structure and rationale |
| ICD | Interface Control Document | Interface boundaries and contracts |
| DDS | Detailed Design Specification | Implementation-level design |
| DMP | Data Management Plan | Data governance and lifecycle |
| SEC | Security Requirements Specification | Security requirements and controls |
| THR | Threat Model | Threats, attack paths, mitigations |
| CMP | Configuration Management Plan | Configuration and change control |
| VVP | Verification and Validation Plan | Verification/validation strategy |
| TP | Test Plan | Test scope, methods, environments, criteria |
| TR | Test Report | Test execution and evidence |
| REL | Release Record | Release contents, approvals, known issues |
| ADR | Architecture Decision Record | Consequential architecture decision |
| OPS | Operations Manual | Operational procedures |
| INS | Installation Guide | Installation and configuration |
| USER | User Guide | User-facing operation |

A new code requires owner review and a revision to this standard. Do not invent synonyms when an existing type fits.

## 7. Proposed domain vocabulary

| Code | Domain |
|---|---|
| SYS | System-wide |
| SW | Software |
| DATA | Data and information |
| API | API and service contracts |
| SEC | Security and privacy |
| ID | Identity and access management |
| CTX | Context capture and continuity |
| MEM | Memory and retrieval |
| AI | AI model and agent integration |
| UX | User experience and interaction |
| OPS | Operations and deployment |
| TST | Verification and testing |
| GOV | Governance and compliance |

A domain classifies responsibility; it does not replace the artifact type. Avoid ambiguous compound codes and undocumented abbreviations.

## 8. File and directory names

Proposed convention for new or materially revised paths: lowercase kebab-case, with names describing artifact content or function. Examples: software-requirements-specification.md, interface-control-document.md, context-retrieval-service.md.

Keep stable IDs separate from version metadata. A document ID identifies the document across revisions; version identifies a particular revision; approval status identifies authority. Do not embed mutable versions in stable identifiers.

Existing repository paths must not be mass-renamed in this increment. Any migration must preserve links, history, references, and external consumers, and must be planned separately. Existing paths are legacy paths, not permission to create new inconsistent names.

## 9. Document metadata and lifecycle

Controlled engineering documents should state, as applicable: document ID and title; version and lifecycle status; owner; creation/update date; scope and applicability; related requirements, interfaces, decisions, and configuration items; references and evidence; and change history.

Use repository epistemic labels: CONFIRMED, PROPOSED, ASSUMPTION, UNKNOWN, BLOCKED, SUPERSEDED. Do not confuse epistemic status with lifecycle status such as Draft, In Review, Approved, Released, or Retired.

## 10. Modular technical information

Adopt the useful S1000D principle that information is divided into self-contained, reusable, controlled units with explicit identity, applicability, status, and cross-references. Each unit should address one coherent subject, have an accountable owner and stable reference, identify applicable system/software versions, and link to requirements, design, tests, and change records.

This is a conceptual adaptation only. SAEQE is not claiming to implement the S1000D Data Module Code, Common Source Data Base, schema, or publication architecture.

## 11. Traceability and configuration control

Maintain bidirectional traceability where applicable:

Stakeholder need → Requirement → Architecture/design → Implementation/configuration item → Test → Release

Changes to controlled names, identifiers, interfaces, requirements, or baselines require downstream impact review. Preserve superseded identifiers and records; do not silently overwrite decision history.

## 12. Prohibited practices

Non-compliant practices include:
- Creating a brand, codename, mascot, or persona name for a project-owned capability without an explicit approved requirement.
- Using vague headings such as “Master Documents” or “Human Relations” where a technical title is required.
- Renaming components based only on taste, trend, metaphor, or marketing preference.
- Reusing identifiers, inventing undocumented abbreviations, or assigning duplicate identifiers.
- Treating filename, display label, document ID, version, and status as interchangeable.
- Claiming compliance or certification by ATA, NASA, ASD, AIA, SAE, ISO, or IEEE without formal evidence.

## 13. Reference framework and limits

This house standard is informed by selected principles from:
- ATA Specification 100 — historical reference for aviation technical-manual organization and ATA chapter numbering; superseded in the ATA standards program by ATA iSpec 2200.
- ATA iSpec 2200 — aviation maintenance information standards.
- ASD/AIA S1000D — modular technical publications and controlled information units.
- NASA Systems Engineering Handbook — systems engineering lifecycle, technical management, and configuration management practices.
- SAE/EIA-649 — configuration management principles.

These are guidance sources, not a declaration of SAEQE compliance. No certification, endorsement, or conformance assessment is claimed. Any future compliance claim requires review of the applicable current edition, scope, and objective evidence.

## 14. Implementation and enforcement

This is currently a documentation policy. Automated linting, schema validation, identifier registries, pull-request checks, and CI enforcement are NOT IMPLEMENTED unless separately evidenced.

Implementation sequence:
1. Ratify identifier syntax and controlled dictionaries.
2. Inventory existing names, paths, IDs, and cross-references.
3. Approve a backward-compatible migration map.
4. Add machine-readable registries and validation rules.
5. Add automated pull-request checks.
6. Audit exceptions and non-conformities.

Until automation exists, reviewers and agents must perform manual checks and report violations before merge.

## 15. Change history

| Version | Date | Change |
|---|---|---|
| 0.1.0 | 2026-12-02 | Initial proposed standard; confirmed owner principles recorded separately from proposed technical dictionaries. |
