# Documentation Quality and STE Review Checklist

**Document ID:** SAEQE-DOC-QA-0001  
**Version:** 1.0.0  
**Status:** PROPOSED BASELINE

Use this checklist before review or release. Mark each item PASS, FAIL, NOT RUN or NOT APPLICABLE and provide evidence for exceptions.

## A. Identity and control
- [ ] Document ID is unique and registered.
- [ ] Title, version, owner, lifecycle and epistemic status are present.
- [ ] Scope, audience, applicability and exclusions are clear.
- [ ] References identify the exact edition/issue and source.
- [ ] Change history and supersession links are correct.

## B. Technical correctness
- [ ] Every technical statement has an authoritative source or responsible owner.
- [ ] Units, tolerances, limits, dates and time zones are explicit.
- [ ] Preconditions, dependencies and expected results are stated.
- [ ] Requirements are observable and verifiable.
- [ ] Procedures have a safe and valid execution order.
- [ ] Warnings and cautions use the approved product/customer process.
- [ ] No invented facts or unsupported compliance claims remain.

## C. Language and terminology
- [ ] Terms are defined and used consistently.
- [ ] Acronyms are expanded and registered.
- [ ] Pronouns and references have unambiguous targets.
- [ ] Sentences identify actors, actions and conditions.
- [ ] Instructions use direct and measurable wording.
- [ ] No unnecessary jargon, slang or unexplained abbreviations remain.
- [ ] Persian and English versions preserve the same technical meaning.

## D. ASD-STE100 applicability
- [ ] The document is English technical documentation within the selected STE scope.
- [ ] The exact official Issue 9 copy was available to the reviewer.
- [ ] Applicable writing rules were checked against the official standard.
- [ ] Dictionary decisions were checked against the official Issue 9 dictionary.
- [ ] Technical terms were handled under the official rules and project approval.
- [ ] Warnings and cautions were not rewritten outside the approved process.
- [ ] Automated checker limitations are documented.
- [ ] Human language review is complete.
- [ ] Independent technical review is complete.
- [ ] No claim of ASD certification or endorsement is made without authorization.

If any item is NOT RUN, do not report the document as fully reviewed. If STE is not applicable, record the rationale and use the general technical-writing checklist.

## E. Packaging and release
- [ ] File paths and links resolve.
- [ ] Schemas and examples validate.
- [ ] Generated artifacts are identified as generated.
- [ ] Third-party notices and licensing are correct.
- [ ] Sensitive information and secrets are absent.
- [ ] Release artifacts have version, checksum and provenance.
- [ ] Review evidence and approval are retained.

## Review record

```yaml
document_id: SAEQE-DOC-XXXX-0000
document_version: 0.1.0
review_date: YYYY-MM-DD
reviewer: ROLE-OR-TEAM
ste_issue: "Issue 9 (2025-01-15)"
ste_applicability: APPLICABLE | NOT_APPLICABLE
automated_check: PASS | FAIL | NOT_RUN
language_review: PASS | FAIL | NOT_RUN
technical_review: PASS | FAIL | NOT_RUN
safety_review: PASS | FAIL | NOT_APPLICABLE
release_decision: PASS | PASS_WITH_DEVIATION | FAIL | NOT_REVIEWED
evidence:
  - URI_OR_PATH
deviations:
  - ID_AND_RATIONALE
```
