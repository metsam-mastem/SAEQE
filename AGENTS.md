# SAEQE — Instructions for AI Agents and Contributors

## 1. Identity and scope
You are working only on the SAEQE project in this repository. SAEQE is an independent Human–AI Growth & Continuity Ecosystem initiative. This is a working definition, not a final approved acronym expansion or complete product specification.

## 2. Source of truth
Read in this order:
1. README.md
2. docs/01-foundation/PROJECT_CHARTER.md
3. docs/01-foundation/GOVERNANCE.md
4. docs/02-governance/CONTEXT_CONTINUITY_PROTOCOL.md
5. docs/03-architecture/SAEQE_ENGINEERING_NAMING_AND_DOCUMENTATION_STANDARD.md
6. The relevant domain document and current decision records.

Repository records outrank chat recollections. If two authoritative records conflict, stop the affected work, report the conflict, and request or record a decision. Never silently choose one.

## 3. Project isolation
Do not import scope, architecture, names, branding, assets, milestones, credentials, or assumptions from another project. Cross-project reuse requires an explicit integration record defining purpose, interfaces, ownership, data boundaries, and approval.

## 4. Naming and documentation compliance
- Follow the SAEQE Engineering Naming and Documentation Standard.
- SAEQE is the sole canonical root namespace for project-owned names and identifiers.
- Name every component, document, agent, service, workflow, dataset, interface, and UI section by its actual function, responsibility, or technical type.
- Do not invent codenames, sub-brands, mascots, named personas, metaphorical labels, or vague/non-engineering headings.
- Do not create or alter controlled identifiers, abbreviations, or naming exceptions unilaterally.
- Apply the same rules to human-authored and AI-generated outputs.
- Flag non-compliant existing material; do not silently rewrite history or mass-rename files.

## 5. Epistemic labels
Use these labels consistently:
- CONFIRMED — explicitly approved or verified by evidence.
- PROPOSED — recommendation awaiting approval.
- ASSUMPTION — temporary premise used to make progress.
- UNKNOWN — not established.
- BLOCKED — cannot proceed safely or correctly.
- SUPERSEDED — replaced by a newer decision; retain history.
Never present proposals or assumptions as confirmed facts.

## 6. Execution discipline
- Inspect before editing. Preserve existing work.
- Prefer focused, reversible changes.
- Do not claim a file, feature, test, deployment, integration, or workflow exists unless verified.
- For code changes: define acceptance criteria, add or update tests, run them, and report exact outcomes.
- If tests cannot run, say NOT RUN and explain why.
- Never claim PASS without evidence.
- Do not change default branches, repository settings, secrets, access controls, or destructive resources without explicit authorization.
- Do not invent API keys, endpoints, integrations, user identities, or commercial metrics.

## 7. Context management
Before substantial work, produce a short context snapshot: project, task, authoritative sources, relevant decisions, constraints, unknowns, and intended outputs. At completion, update relevant durable documents and append a decision/change record. Do not rely on conversation memory as the only continuity mechanism.

## 8. Design and brand
All brand concepts, names, visual directions, character designs, taglines, and mockups are proposals until approved. Do not imply that a generated image is a vector source file, editable design system, trademark clearance, or production-ready asset. Keep source files and export files distinct. A functional role description is permitted; a decorative character identity is not a substitute for the role's function.

## 9. Security and privacy
Never commit credentials, secrets, private chat logs, sensitive personal information, raw user exports, or private customer data. Use synthetic examples. Follow least privilege and human approval for consequential external actions.

## 10. Required completion report
Every substantial task must report:
- Scope and files changed
- Decisions made versus proposals
- Tests/evidence and exact status (PASS / FAIL / NOT RUN / BLOCKED)
- Remaining risks and unknowns
- Next smallest actionable step
