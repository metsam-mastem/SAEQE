# Product Requirements — Discovery Baseline

**Document ID:** SAEQE-PRD-001  
**Version:** 0.1.0  
**Status:** DISCOVERY DRAFT — not approved for implementation

## 1. Product hypothesis
Users need a reliable way to resume meaningful work across separate AI conversations and tools without repeatedly reconstructing project context.

## 2. MVP problem statement
A user has a project with several notes, decisions, and open tasks. They start a new session or switch models and cannot reliably recover the current state, authoritative decisions, and next action.

## 3. Primary persona hypothesis
Independent knowledge worker or creator managing multiple ongoing projects. This persona must be validated; it is not a confirmed target market.

## 4. Core user journey
1. Create a workspace and project.
2. Import or write a small set of context items.
3. Label each item with source, date, status, and project.
4. Search for relevant information.
5. Review retrieved source material and provenance.
6. Generate a context packet for a task.
7. Resume the task in a new session using the packet.
8. Correct, export, or delete stored information.

## 5. Functional requirements
- FR-001: A user can create and rename a workspace/project.
- FR-002: A user can add text notes and import supported text documents.
- FR-003: Every stored item records source, timestamp, project scope, and epistemic status.
- FR-004: A user can search items by keyword and filter by project/status.
- FR-005: Search results expose source references and distinguish original text from generated summaries.
- FR-006: A user can create and update decision and task records.
- FR-007: A user can generate a context packet from selected project records.
- FR-008: A user can export project records in a documented portable format.
- FR-009: A user can correct and delete records.
- FR-010: The system records relevant create/update/delete/export events.
- FR-011: The system must not execute external actions in this MVP.
- FR-012: The system must show when information is missing, stale, or contradictory.

## 6. Non-functional requirements
- NFR-001: Local development setup is reproducible from documented instructions.
- NFR-002: No secrets or personal data are required in test fixtures.
- NFR-003: Data export is human-readable and machine-readable.
- NFR-004: Core workflows remain usable without a paid model API.
- NFR-005: Retrieval results expose provenance.
- NFR-006: Deletion behavior and backup limitations are documented.
- NFR-007: UI supports RTL and LTR at the information architecture level.
- NFR-008: Keyboard and touch navigation are supported.
- NFR-009: Errors are actionable and do not silently discard user input.

## 7. Out of scope
- Autonomous agents that act on external services.
- Multi-user collaboration and enterprise roles.
- Voice, video, and social integrations.
- Fine-tuning or training foundation models.
- Claims of perfect recall or zero hallucination.

## 8. Acceptance criteria for a demonstrator
- Given a project with at least 20 synthetic context records, user can retrieve a selected record by keyword and project filter.
- Every result displays source and status.
- User can create a decision and mark it PROPOSED or APPROVED.
- User can generate a context packet containing selected records and next action.
- Export produces a parseable file with all required metadata.
- Delete removes the record from normal retrieval and reports any retention/backup caveat.
- Automated tests cover the above behaviors.

## 9. Open questions
- Which segment and platform are first?
- Is local-first mandatory or is self-hosted server sufficient?
- Which file formats are essential for the first pilot?
- What is the minimum useful retrieval quality?
- What data retention and backup guarantees can actually be delivered?
