# Engineering Naming and Documentation Rules

**Document ID:** SAEQE-DOC-NAM-0002  
**Version:** 0.1.1  
**Status:** APPROVED FOR BASELINE DEVELOPMENT — 2026-12-02

## 1. Objectives
Names and documents must be unambiguous, stable, searchable, machine-validatable and traceable to owners, requirements, interfaces, tests and configuration items.

## 2. Naming hierarchy
PORTFOLIO → SYSTEM-OF-SYSTEMS → CONSTITUENT-SYSTEM → SEGMENT → SUBSYSTEM → COMPONENT → CONFIGURATION-ITEM.

A repository is a delivery/version-control boundary; it is not automatically a system boundary.

## 3. Identifier rules
Identifiers are immutable, unique within the SAEQE namespace, uppercase ASCII, hyphen-separated and never recycled.

| Artifact | Pattern | Example |
|---|---|---|
| Document | SAEQE-DOC-TYPE-NNNN | SAEQE-DOC-ARCH-0001 |
| Requirement | SAEQE-REQ-DOMAIN-NNNN | SAEQE-REQ-INT-0001 |
| System | SAEQE-SYS-DOMAIN-NNNN | SAEQE-SYS-INT-0001 |
| Subsystem | SAEQE-SUB-DOMAIN-NNNN | SAEQE-SUB-KNW-0001 |
| Interface | SAEQE-IF-DOMAIN-NNNN | SAEQE-IF-API-0001 |
| Data contract | SAEQE-DATA-DOMAIN-NNNN | SAEQE-DATA-EVT-0001 |
| Configuration item | SAEQE-CI-DOMAIN-NNNN | SAEQE-CI-SW-0001 |
| Test case | SAEQE-TST-DOMAIN-NNNN | SAEQE-TST-INT-0001 |
| Verification record | SAEQE-VRF-NNNN | SAEQE-VRF-0001 |
| Validation record | SAEQE-VAL-NNNN | SAEQE-VAL-0001 |
| Decision | SAEQE-ADR-NNNN | SAEQE-ADR-0001 |
| Change request | SAEQE-ECR-NNNN | SAEQE-ECR-0001 |
| Risk | SAEQE-RSK-NNNN | SAEQE-RSK-0001 |
| Action item | SAEQE-ACT-NNNN | SAEQE-ACT-0001 |

NNNN is a zero-padded sequential allocation. Never infer ownership or status from an identifier alone.

## 4. Controlled document type codes
CHR Charter; CONOPS Concept of Operations; STK Stakeholder Needs/Requirements; SRD System Requirements Document; SRS Software Requirements Specification; ARCH Architecture Description; ICD Interface Control Document; DDS Detailed Design Description; DMP Data Management Plan; CMP Configuration Management Plan; SEC Security Plan/Requirements; THR Threat Model; VVP Verification and Validation Plan; TP Test Plan; TR Test Report; REL Release Record; ADR Architecture Decision Record; OPS Operations Manual; MAINT Maintenance Manual; GLO Glossary; PLN Plan/Roadmap; REG Register.

New codes require a dictionary entry and rationale.

## 5. File and directory conventions
- New paths use lowercase kebab-case.
- Use descriptive nouns and avoid unexplained abbreviations.
- Do not embed mutable version numbers in filenames unless multiple controlled baselines must coexist.
- Keep stable document IDs inside metadata.
- Preserve established paths; rename only through an approved migration with link repair.
- Use README.md as the entry point to a directory or component.
- Keep source documents separate from generated output.

## 6. Document metadata
Controlled documents state, as applicable: ID/title, version, lifecycle status, epistemic status, owner, approval authority/date, configuration baseline, scope, related requirements/interfaces/decisions, references/evidence and revision history.

Lifecycle status: DRAFT, IN_REVIEW, APPROVED, RELEASED, RETIRED.  
Epistemic status: CONFIRMED, PROPOSED, ASSUMPTION, UNKNOWN, BLOCKED, SUPERSEDED.

## 7. Clean Code rules
- Use language-native formatters and linters.
- Names express intent and domain meaning.
- Functions have one coherent responsibility and testable interfaces.
- Avoid hidden side effects, mutable global state and unexplained magic values.
- Prefer explicit dependencies and cohesive modules.
- Validate external input at boundaries.
- Handle errors explicitly; never silently swallow failures.
- Use types and schemas at integration boundaries.
- Test observable behavior.
- Comments explain rationale and constraints, not obvious code.
- Public APIs require compatibility and deprecation policies.

## 8. Aerospace technical-information practices
- Use ATA iSpec 2200 only for aviation maintenance information structures and ATA system numbering where applicable.
- Treat ATA Spec 100 as a legacy reference, not a current default.
- Use S1000D data-module principles only where the project needs modular technical publications with applicability, status, provenance and controlled reuse. Full S1000D adoption requires its own issue baseline, business rules, schemas and publication workflow.
- Use ASD-STE100 Issue 9 for applicable English technical procedures where controlled-language writing is required. Do not claim ASD-STE100 compliance for Persian text.
- Use AS9100 quality-management practices only where an organizational QMS scope is explicitly established.
- Never apply aviation-specific codes to unrelated software concepts merely for appearance.

## 9. Traceability
Need → Requirement → Architecture Element → Interface / CI → Implementation → Test → Evidence → Release.

Changes to names, identifiers, schemas or interfaces require impact analysis. Retired IDs remain resolvable and are never reused.

## 10. Prohibited practices
No metaphorical names in functional technical namespaces; no ambiguous acronyms without dictionary entries; no recycled identifiers; no filenames as the only version/status source; no standards-compliance claims without objective evidence; no unreviewed mass renaming.

## 11. System-of-Systems boundary
This document governs SAEQE integration artifacts. Each constituent repository retains its own namespace, coding standard, document control and release lifecycle. Shared identifiers are used only when an interface contract explicitly defines them.
