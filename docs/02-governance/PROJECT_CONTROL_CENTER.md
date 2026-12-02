# SAEQE Project Control Center

**Document ID:** SAEQE-PMO-001 · **Status:** ACTIVE OPERATING POLICY · **Version:** 1.0.0

## Mission
Keep SAEQE coherent, evidence-based, traceable, and deliverable. The repository is the durable project record. No work is complete merely because a draft, branch, or commit exists.

## Source-of-truth hierarchy
1. Explicit current instruction from the project owner.
2. Ratified decision records and governance policy.
3. Approved requirements and architecture documents.
4. Active task register and milestone acceptance criteria.
5. Implementation, test, research, and asset evidence.
6. Proposals and exploratory material.
7. Conversation history (input only; not a substitute for repository records).

If two sources of equal authority conflict, mark affected work BLOCKED and create a decision item.

## Work item lifecycle
`INBOX → TRIAGED → READY → IN_PROGRESS → REVIEW → VERIFIED → DONE`

Holding/terminal states: BLOCKED (dependency/decision/evidence gap), DEFERRED (intentionally outside active milestone), CANCELLED (owner-approved removal), SUPERSEDED (replaced; preserve link).

A task moves to DONE only when acceptance criteria are met, changes are committed and reviewed, required checks have evidence, docs/decision log/asset manifest are updated, no critical dependency remains, and completion points to exact commit/PR/evidence.

## Branch and pull-request policy
- `main` is canonical integration branch.
- Use one focused branch per coherent change.
- PRs state purpose, scope, non-goals, dependencies, risks, acceptance criteria, validation, and proposal status.
- Squash merge focused documentation/asset increments after inspection and validation.
- Never force-push shared branches or rewrite history to hide mistakes.
- Do not merge a PR solely because it is open or old.
- Stale/diverged PRs must be reconciled or ported to a fresh branch after reviewing conflicts.
- Do not change repository settings, secrets, permissions, destructive resources, or unrelated project integration without explicit owner authorization.
- Cross-project integration is contract-first and decision-gated. Shared interfaces do not imply repository/code/data merging.

## Autonomy and approval matrix
| Action | Authority |
|---|---|
| Inspect repository, branches, PRs, docs, checks | Project lead |
| Fix broken links, stale status, missing docs | Project lead; document change |
| Create focused branches, tests, asset manifests, PRs | Project lead |
| Merge low-risk scoped PRs with verified checks or documented exception | Project lead |
| Reconcile stale branches without deleting source history | Project lead; fresh PR |
| Change core product direction, identity canon, legal terms, licensing, data policy, public commitments | Project owner |
| Merge code/data/assets from another project or connect external accounts | Separate explicit integration decision and owner approval |
| Delete branches/data/repositories/credentials or rewrite history | Explicit owner approval |

## Required task record
Every task has stable ID, priority, lifecycle status, owner, outcome, scope/non-goals, acceptance criteria, dependencies/risks, source decisions/files, evidence/completion commit/PR, and next action.

## Priority model
P0 security/data-loss/canonical-build/release blocker; P1 foundational dependency; P2 active milestone; P3 quality improvement; P4 exploratory. One primary milestone; maximum three coherent in-progress workstreams.

## Quality gates
- G0 Scope: belongs to SAEQE and aligns with decisions.
- G1 Design: requirements, risks, interfaces, acceptance criteria exist.
- G2 Build: implementation/assets/docs exist with provenance.
- G3 Verify: tests, link checks, accessibility, review and manual checks recorded.
- G4 Integrate: PR merged; canonical main re-read and verified.
- G5 Close: task register, changelog, active context and handoff updated.

A gate may be N/A only with a reason.

## Cadence
At each substantial session: inspect main/PRs/issues/context; select smallest high-value unblocked task; update register; execute and validate; merge only after review; re-fetch canonical main; update changelog/context/next actions.

## Current milestone
**M1 — integrated architecture and first local Memory & Continuity vertical slice.** Exit requires consistent docs/navigation, a fully tracked work queue, green quality workflow, owner disposition of creative canon, complete asset provenance, stale branches/PRs reconciled or explicitly blocked, and a specified next product vertical slice.
