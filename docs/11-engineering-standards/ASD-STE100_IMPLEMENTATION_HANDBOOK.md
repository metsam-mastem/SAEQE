# ASD-STE100 Issue 9 — SAEQE Implementation Handbook

**Document ID:** SAEQE-DOC-LANG-0001  
**Version:** 1.0.0  
**Status:** INTERNAL GUIDANCE — NOT AN ASD PUBLICATION  
**Reference baseline:** ASD-STE100 Simplified Technical English, Issue 9, 2025-01-15  
**Last source check:** 2026-12-02

## 1. Purpose and legal boundary

This handbook explains how SAEQE authors can apply controlled technical English to suitable technical publications. It is an independently written implementation guide. It is not the ASD-STE100 standard, an official translation, an authorized training course or a certification instrument.

ASD owns ASD-STE100 and its registered name. The official standard is available from ASD without charge through its request process. Free access does not grant permission to republish the complete standard. This repository therefore does not reproduce the official dictionary, complete rule wording, official examples or full pages. Obtain and use the current official copy for normative decisions.

Official source: https://www.asd-ste100.org/  
Official download request: https://asd-ste100.org/STE_downloads.html

## 2. What STE is

ASD-STE100 is a controlled natural language for technical documentation. It reduces avoidable ambiguity by controlling vocabulary, word meanings, parts of speech, grammar and sentence construction. It was developed for maintenance documentation and is now used in other technical domains.

Issue 9 has two main parts:
- Part 1: writing rules.
- Part 2: controlled dictionary.

The current issue contains 53 writing rules arranged in nine sections and eight general recommendations. The dictionary distinguishes approved vocabulary from entries that are not approved for the specified use. The official dictionary and rule text remain authoritative.

STE is not:
- A general-purpose replacement for English.
- A translation standard that removes the need for technical review.
- A guarantee that a procedure is safe or technically correct.
- A reading-grade score.
- A synonym list that can be reconstructed from internet summaries.
- A certification automatically achieved by using short sentences.

## 3. Where SAEQE should apply it

Apply an STE review when SAEQE produces English technical material that benefits from controlled language, especially:
- Installation, configuration and maintenance procedures.
- Troubleshooting and fault-isolation instructions.
- Operator and service manuals.
- Safety-related technical instructions, subject to competent safety review.
- Hardware/software integration instructions.
- Technical training material and controlled work instructions.

Do not automatically apply it to marketing copy, fiction, informal chat, source-code identifiers, legal text or every user-interface string. Define the intended audience, purpose and governing requirements first.

Do not claim ASD-STE100 conformity for Persian text. Persian technical writing requires its own controlled terminology, grammar policy and review process.

## 4. The nine rule areas — practical learning map

The following is an original topic map, not a reproduction of the official rules:

1. **Words:** select permitted vocabulary and use each word with its controlled meaning and grammatical role.
2. **Noun groups:** keep noun phrases clear; avoid long stacks of nouns that hide relationships.
3. **Verbs:** use direct, controlled verb forms and avoid unnecessary nominalizations.
4. **Sentences:** keep sentence structure direct and make the actor and action clear.
5. **Procedures:** express actions in a sequence that a reader can perform and verify.
6. **Warnings and cautions:** use the governing safety format and approved hazard language; do not improvise warning templates.
7. **Punctuation and typography:** use punctuation and visual structure consistently to support correct interpretation.
8. **Paragraphs and organization:** keep one main subject or action in a paragraph and make information easy to locate.
9. **General style:** remove ambiguity, unnecessary words and hidden assumptions.

The official Issue 9 contains the normative rules and should be consulted for the exact rule number, conditions, exceptions and examples.

## 5. Practical writing method

### 5.1 Define the communication task
Record document type, reader, task, environment, prerequisites, expected result and consequence of misunderstanding.

### 5.2 Write the technical truth first
Confirm the actual component, state, value, direction, tool, condition and expected result with the responsible engineer. Language editing must not change engineering meaning.

### 5.3 Use one action per procedural step
Use an explicit actor where needed. State the object and the expected state. Put prerequisites before the action. State how the reader confirms success.

### 5.4 Control terms
Use one approved project term for one concept. Define technical nouns and verbs in a project terminology register. Do not treat a word as approved STE vocabulary merely because it appears in ordinary English.

### 5.5 Check the official dictionary
For each significant non-technical word, verify the word, part of speech, approved meaning and permitted forms in the official Issue 9 dictionary. If it is not approved for the intended use, select an allowed alternative or classify and approve it as a project technical term only when the official rules permit that treatment.

### 5.6 Review the result
Use an STE-aware checker as a support tool, then perform a human technical review and an independent language review. A checker cannot decide whether a procedure is safe, complete or correct.

## 6. Original examples

These examples are written for this handbook. They are not examples copied from ASD-STE100.

| Less direct wording | Clearer candidate | Review question |
|---|---|---|
| It is necessary to carry out an inspection of the connector. | Inspect the connector. | Is the reader authorized and is the inspection method defined? |
| The operator should make sure that the switch is in the OFF position. | Make sure that the switch is OFF. | Is this wording permitted by the official dictionary and applicable procedure rules? |
| In the event that the value is above the limit, perform a shutdown. | If the value is above the limit, stop the system. | Is “stop” technically equivalent to the required shutdown action? |
| The configuration of the service can be changed by the user. | The user can change the service configuration. | Is the actor and permission correct? |

A shorter sentence is not automatically a better or compliant sentence. Preserve conditions, safety information, technical precision and required terminology.

## 7. Project terminology governance

Maintain a controlled terminology record with these fields:

- Term ID.
- Preferred term.
- Definition written by SAEQE.
- Part of speech where relevant.
- Domain and applicability.
- Approved variants and prohibited project synonyms.
- Source/authority.
- STE dictionary check: APPROVED / NOT APPROVED / TECHNICAL TERM REVIEW / NOT CHECKED.
- Reviewer, date and evidence.
- Status and supersession link.

Do not copy the ASD dictionary into the project registry. Store the minimum metadata needed to record a review decision and cite the official edition/page or entry locator where permitted.

## 8. Safety-critical content

For warnings, cautions, hazards, limits and maintenance actions:
- Use the applicable customer and product safety process.
- Preserve the approved hazard classification and consequence.
- Do not invent a warning or caution from a language model.
- Verify the procedure with a qualified technical authority.
- Record independent review and approval.
- Treat ambiguity, missing prerequisites and unverifiable results as blockers.

STE review is a language-quality activity. It is not a safety assessment or engineering authorization.

## 9. AI-assisted authoring policy

AI may:
- Draft a first version from approved source material.
- Identify long or ambiguous sentences.
- Suggest simpler candidate wording.
- Check consistency against a project terminology register.
- Produce a review report and trace each change to its source.

AI must not:
- Invent technical facts, limits, part numbers or maintenance actions.
- silently change the meaning of a warning, requirement or procedure.
- claim dictionary approval without checking the official Issue 9 source.
- claim STE compliance based only on readability or a model score.
- publish controlled instructions without human approval.

For AI-assisted content, retain source provenance, prompt/tool version where required, change history, automated findings and human reviewer approval. Follow the official ASD guidance on responsible AI use in STE environments.

## 10. Review outcomes

Use these outcomes:
- **PASS:** all defined checks completed; no unresolved language or technical issue remains.
- **PASS WITH DEVIATION:** a documented exception is accepted by the responsible authority.
- **FAIL:** one or more mandatory checks fail.
- **NOT REVIEWED:** no adequate review evidence exists.
- **NOT APPLICABLE:** scope analysis explains why STE does not apply.

Do not use “ASD certified” or “ASD approved” for SAEQE documents without an explicit authorization from ASD.

## 11. Conformance evidence

A review record should identify:
- Document ID and revision.
- Official ASD-STE100 issue used.
- Applicable document scope.
- Reviewer and date.
- Dictionary-check method and limitations.
- Automated tool and version, if used.
- Findings and dispositions.
- Technical reviewer and approval.
- Exceptions and rationale.
- Final status.

## 12. Change monitoring

Check the official ASD website before each controlled publication baseline and at least once per planned standards review cycle. If a new issue is released, record the new issue, perform an impact assessment and update this handbook. Never silently mix rules or dictionary entries from different issues.
