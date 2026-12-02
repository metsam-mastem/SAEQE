# SAEQE Engineering Naming and Documentation Standard

**Document ID:** SAEQE-DOC-STD-0001  
**Version:** 0.1.0  
**Status:** APPROVED FOR BASELINE DEVELOPMENT — delegated project authority, 2026-12-02  
**Owner:** SAEQE project owner  
**Date:** 2026-12-02

## 1. Purpose

Establish a controlled, technically meaningful naming and documentation system. Names should communicate function, engineering type, responsibility, or controlled classification. This document is a proposal and does not silently override existing approved decisions.

## 2. Scope

Applies to systems, subsystems, services, modules, packages, agents, workflows, datasets, interfaces, requirements, UI labels, documents, diagrams, repositories, directories, files and generated artifacts.

Established third-party product names, standards titles, protocol names and proper nouns may retain their established names when referenced accurately.

## 3. Canonical namespace

SAEQE is the canonical root namespace for project-owned engineering identifiers. Avoid parallel project names, unexplained codenames, metaphorical labels, or personality-based names as substitutes for functional component names.

**Important distinction:** creative character names, if explicitly approved as part of the lightning-entity fiction/brand, are presentation identities only. They must never replace functional service, package, API, database, capability, security-role or workflow identifiers. For example, a fictional entity label does not rename the Context Retrieval Service or Policy Evaluation Service.

## 4. Naming principles

Every engineering name should be:
- Functional and specific.
- Stable across implementation refactors.
- Consistent with controlled vocabulary.
- Traceable to owner, requirements, interfaces, tests and lifecycle.
- Non-duplicative and technology-neutral where practical.

Avoid undocumented abbreviations, names dependent on private context, decorative terms in technical namespaces, and ambiguous synonyms.

## 5. Proposed identifier classes

Identifiers are immutable once allocated and must never be recycled.

| Class | Proposed syntax | Purpose |
|---|---|---|
| Document | SAEQE-DOC-TYPE-NNNN | Controlled document identity |
| Requirement | SAEQE-REQ-DOMAIN-NNNN | Testable requirement |
| Configuration item | SAEQE-CI-DOMAIN-NNNN | Controlled system/software/data item |
| Interface | SAEQE-IF-DOMAIN-NNNN | Interface identity |
| Data contract | SAEQE-DATA-DOMAIN-NNNN | Governed schema |
| API contract | SAEQE-API-DOMAIN-NNNN | API identity |
| Test | SAEQE-TST-DOMAIN-NNNN | Test case/procedure |
| Verification plan | SAEQE-VVP-NNNN | Verification/validation plan |
| Test report | SAEQE-TR-NNNN | Test evidence |
| Architecture decision | SAEQE-ADR-NNNN | Architecture decision |
| Project decision | SAEQE-DEC-NNNN | Decision log entry |
| Engineering change | SAEQE-ECR-NNNN | Change request |

## 6. Proposed document type vocabulary

| Code | Document type |
|---|---|
| CHR | Project Charter |
| CONOPS | Concept of Operations |
| STK | Stakeholder Requirements |
| SRD | System Requirements |
| SRS | Software Requirements |
| ARCH | Architecture Description |
| ICD | Interface Control Document |
| DDS | Detailed Design Specification |
| DMP | Data Management Plan |
| SEC | Security Requirements |
| THR | Threat Model |
| CMP | Configuration Management Plan |
| VVP | Verification and Validation Plan |
| TP | Test Plan |
| TR | Test Report |
| REL | Release Record |
| ADR | Architecture Decision Record |
| OPS | Operations Manual |
| INS | Installation Guide |
| USER | User Guide |

New codes require review; do not invent synonyms when an existing type fits.

## 7. Proposed domain vocabulary

| Code | Domain |
|---|---|
| SYS | System-wide |
| SW | Software |
| DATA | Data and information |
| API | API and service contracts |
| SEC | Security and privacy |
| ID | Identity and access |
| CTX | Context capture and continuity |
| MEM | Memory and retrieval |
| AI | AI model and agent integration |
| UX | User experience |
| OPS | Operations and deployment |
| TST | Verification and testing |
| GOV | Governance |

A domain classifies responsibility; it does not replace artifact type.

## 8. File and directory names

Proposed convention for new paths: lowercase kebab-case, with names describing artifact content or function. Keep stable IDs separate from version metadata. Existing paths must not be mass-renamed in this increment. Any migration must preserve links, history, references and external consumers.

## 9. Document metadata and lifecycle

Controlled documents should state, as applicable: document ID/title, version, lifecycle status, owner, creation/update date, scope, related requirements/interfaces/decisions, references/evidence and change history.

Keep epistemic status distinct from lifecycle status:
- Epistemic: CONFIRMED, PROPOSED, ASSUMPTION, UNKNOWN, BLOCKED, SUPERSEDED.
- Lifecycle: Draft, In Review, Approved, Released, Retired.

## 10. Modular technical information

Adopt the useful S1000D principle that information is divided into self-contained, reusable, controlled units with explicit identity, applicability, status and cross-references. This is a conceptual adaptation only. SAEQE does not claim to implement S1000D schemas, data-module codes, common source databases or publication architecture.

## 11. Traceability and configuration control

Maintain bidirectional traceability where applicable:

Stakeholder need → Requirement → Architecture/design → Implementation/configuration item → Test → Release

Changes to controlled names, identifiers, interfaces, requirements or baselines require downstream impact review. Preserve superseded identifiers and records; do not silently overwrite decision history.

## 12. Prohibited practices

- Creating a project-owned technical component name based only on metaphor, personality, trend or marketing preference.
- Using vague document titles where a specific technical title is required.
- Reusing identifiers or inventing undocumented abbreviations.
- Treating filename, display label, document ID, version and status as interchangeable.
- Claiming standards compliance or certification without formal evidence.
- Using fictional entity names as replacements for functional technical identifiers.

## 13. Reference framework and limits

This proposal is informed by selected principles from ATA iSpec 2200, ASD/AIA S1000D, NASA Systems Engineering Handbook and SAE/EIA-649 configuration-management practices. These are guidance references, not a declaration of SAEQE compliance, certification or endorsement. Any compliance claim requires review of the applicable current edition and objective evidence.

## 14. Implementation and enforcement

This is currently a documentation proposal. Automated identifier registries, linting, schema validation and CI enforcement are not implemented unless separately evidenced.

Implementation sequence:
1. Ratify identifier syntax and controlled dictionaries.
2. Inventory existing names, paths, IDs and cross-references.
3. Approve a backward-compatible migration map.
4. Add machine-readable registries and validation rules.
5. Add automated pull-request checks.
6. Audit exceptions and non-conformities.

## 15. System-of-Systems extension

This document governs SAEQE product-local naming. Cross-project integration artifacts, SoS requirements, interfaces, configuration items, controlled documents and shared terminology additionally follow [SAEQE System-of-Systems Engineering Naming and Documentation Rules](../09-system-of-systems/ENGINEERING_NAMING_AND_DOCUMENTATION_RULES.md). The SoS extension supplements this document; it does not authorize mass renaming of existing repositories or reuse of SAEQE identifiers inside constituent systems. Each constituent system retains its own identifier namespace unless an interface contract explicitly defines a shared identifier.

## 16. Change history

| Version | Date | Change |
|---|---|---|
| 0.1.0 | 2026-12-02 | Initial proposed standard; technical dictionaries and identifier syntax await owner review. |
