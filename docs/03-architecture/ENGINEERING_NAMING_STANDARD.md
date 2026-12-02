# SAEQE Engineering Naming and Documentation Standard

**Document ID:** SAEQE-DOC-STD-0001  
**Version:** 0.2.0  
**Status:** APPROVED FOR BASELINE DEVELOPMENT — owner-directed update, 2026-12-02  
**Owner:** SAEQE project owner  
**Date:** 2026-12-02

## 1. Purpose

Establish a controlled naming and documentation system that combines meaningful conceptual identities with precise, testable engineering identifiers.

## 2. Scope

Applies to systems, subsystems, services, modules, packages, agents, workflows, datasets, interfaces, requirements, UI labels, documents, diagrams, repositories, directories, files and generated artefacts.

Established third-party product names, standards titles, protocol names and proper nouns retain their established names when referenced accurately.

## 3. Canonical namespace and two-level naming

SAEQE is the canonical root namespace for SAEQE-owned identifiers. The system uses two complementary naming layers:

1. **Semantic identity layer:** registered conceptual names such as SAEQE, JARYAN, KAAVAAK, SHEED, QATRE and MADAR. These may name products, capability families, architecture patterns or user-facing concepts.
2. **Functional engineering layer:** explicit names for APIs, schemas, executable components, security controls, tests and data fields. Examples: `memory-record`, `source-record`, `incident-case`, `workflow-run`, `evidence-link`.

A semantic name never substitutes for a functional interface name or testable requirement.

## 4. Naming principles

Every engineering name should be functional or semantically registered, specific, stable across refactors, consistent with controlled vocabulary, traceable to owner/requirements/interfaces/tests/lifecycle and non-duplicative.

Avoid undocumented abbreviations, ambiguous synonyms, private-context-dependent names and decorative labels in machine interfaces.

## 5. Identifier classes

Identifiers are immutable once allocated and must never be recycled.

| Class | Syntax | Purpose |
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

## 6. Document type and domain vocabularies

Retain established codes in the existing register. New codes require review; do not invent synonyms when an existing type fits. Domain codes classify responsibility and do not replace artefact type.

## 7. File and directory names

New paths use lowercase kebab-case and describe artefact content or function. Stable IDs are separate from version metadata. Existing paths are not mass-renamed. Migration must preserve links, history, references and external consumers.

## 8. Document metadata and lifecycle

Controlled documents state, as applicable: ID/title, version, lifecycle status, owner, dates, scope, related requirements/interfaces/decisions, references/evidence and change history.

Epistemic status: CONFIRMED, PROPOSED, ASSUMPTION, UNKNOWN, BLOCKED, SUPERSEDED.  
Lifecycle status: Draft, In Review, Approved, Released, Retired.

## 9. Modular technical information

Adopt the useful S1000D principle that information is divided into self-contained, reusable, controlled units with explicit identity, applicability, status and cross-references. This is a conceptual adaptation only; SAEQE does not claim S1000D schema or publication-system compliance.

## 10. Traceability and configuration control

Maintain bidirectional traceability where applicable:

Stakeholder need → Requirement → Architecture/design → Implementation/configuration item → Test → Release.

Changes to names, identifiers, interfaces, requirements or baselines require downstream impact review. Preserve superseded identifiers and records.

## 11. Prohibited practices

- Unregistered metaphors or undocumented abbreviations in controlled namespaces.
- Metaphorical names replacing functional API/schema/security/test identifiers.
- Reusing identifiers or conflating filename, ID, version, status and title.
- Claiming standards compliance or certification without objective evidence.
- Using fictional entity names as replacements for functional technical identifiers.

## 12. Reference framework and limits

Informed by selected principles from ATA iSpec 2200, ASD/AIA S1000D, ASD-STE100, NASA Systems Engineering Handbook and configuration-management practices. These references do not imply SAEQE compliance, certification or endorsement.

## 13. Implementation and enforcement

This remains a documentation baseline. Automated registries, linting and graph validation are subsequent implementation tasks. The controlled semantic vocabulary and addressing model are defined in [Semantic Architecture](../10-semantic-architecture/README.md).

## 14. System-of-Systems extension

Cross-project artefacts additionally follow [SoS naming rules](../09-system-of-systems/ENGINEERING_NAMING_AND_DOCUMENTATION_RULES.md) and [the semantic lexicon](../10-semantic-architecture/CONTROLLED_LEXICON.md). Constituent systems retain their own identifier namespaces unless a versioned interface contract explicitly defines a shared identifier.

## 15. Change history

| Version | Date | Change |
|---|---|---|
| 0.1.0 | 2026-12-02 | Initial proposed standard. |
| 0.2.0 | 2026-12-02 | Introduced controlled semantic identity layer alongside functional engineering identifiers; linked the semantic architecture baseline. |
