# Project Governance

**Status:** PROPOSED BASELINE

## Authority
The project owner is the final authority for product direction, scope, brand approval, external commitments, data policy, and releases. AI agents may research, draft, implement approved tasks, and recommend decisions; they do not silently ratify strategic choices.

## Decision classes
- D0 Editorial: spelling, formatting, non-semantic organization.
- D1 Reversible implementation: isolated changes within approved requirements.
- D2 Product/architecture: changes to requirements, interfaces, data model, or technical direction.
- D3 Strategic/legal/commercial: mission, target market, brand, pricing, licensing, privacy policy, public claims, partnerships, release commitments.

D0 and bounded D1 work may proceed under repository rules. D2 requires a recorded rationale and review. D3 requires explicit owner approval.

## Decision record format
Each decision record must include:
- ID and date
- Status: PROPOSED / APPROVED / REJECTED / SUPERSEDED
- Context and problem
- Options considered
- Decision and rationale
- Consequences and risks
- Approver and evidence
- Related documents and superseding decision

## Evidence states
PASS = criteria tested and passed with recorded evidence.  
FAIL = tested and failed.  
NOT RUN = not executed.  
BLOCKED = unable to execute due to a named dependency or permission.

## Change control
Material changes must update relevant documents, changelog, and decision records. Preserve superseded decisions. Never rewrite a historical decision to make the current state appear cleaner.

## Release gate
A release requires scope, acceptance criteria, tests, security/privacy review proportional to risk, known limitations, migration/rollback notes where relevant, and explicit approval. Documentation-only scaffolding must not be described as a functioning product.
