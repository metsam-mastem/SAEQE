# Technical Writing and Terminology Handbook

**Document ID:** SAEQE-DOC-WRITE-0001  
**Version:** 1.0.0  
**Status:** PROPOSED BASELINE

## 1. Writing principles

Every technical document should be correct, clear, complete for its purpose, consistent, traceable, maintainable and usable by its intended reader.

Use one principal idea per sentence where practical; explicit actors and actions; concrete nouns and precise verbs; defined terms consistently; SI units unless the governing domain requires otherwise; explicit date formats, time zones and numeric precision; tables for comparisons and lists for procedures; preconditions, postconditions and expected results for executable instructions; stable references to requirements, interfaces, tests and source evidence.

Avoid ambiguous pronouns, unexplained acronyms, unbounded terms such as “fast” or “secure” without measurable criteria, mixing requirements/rationale/design/test method in one statement, marketing language in requirements and unverified compliance statements.

## 2. Requirement writing pattern

```text
[ID] The <system/component> shall <observable action or property>
under <defined condition> within <measurable limit>.
```

A requirement must be singular, necessary, feasible, unambiguous, verifiable and traceable. Avoid “should”, “may”, “etc.” and vague qualifiers in mandatory requirements. Define verification by test, analysis, inspection or demonstration.

Original example: `SAEQE-REQ-SEC-0001: The API shall reject an unauthenticated request to a protected resource.`

## 3. Procedure writing pattern

A procedure should state purpose/applicability; required skill or authorization; tools/materials/protective equipment; preconditions and system state; numbered actions in execution order; expected result after critical actions; recovery or stop condition; completion evidence and return-to-service authority.

Do not make the reader infer a tool, component, direction, threshold or safe state.

## 4. Terminology record

Use one canonical term per concept. Record stable term ID, preferred term and definition, domain/bounded context, synonyms/aliases/prohibited variants, language/locale, source/provenance, status/owner, first-use acronym expansion and API/schema identifier where applicable.

The same word may have different meanings in different bounded contexts. Define context-qualified terms rather than forcing false unification.

## 5. Acronym policy

Expand an acronym at first use in each independently distributed document; add it to the controlled glossary; do not create an acronym solely to make a product name appear technical; do not reuse an acronym with a different meaning; keep official standard names and issue numbers exact; mark unresolved expansions as unresolved.

## 6. Persian and English

SAEQE may use Persian, English and Latin identifiers. English technical identifiers remain stable and machine-readable. Persian explanations must preserve technical meaning. A Persian translation is not an official ASD-STE100 translation. STE conformity claims apply only to applicable English text and approved process. Maintain separate Persian terminology and writing rules rather than translating English grammar literally.

## 7. AI and translation review

Use a source-first workflow: approved source → terminology lock → draft → language review → technical review → safety/legal review where applicable → release. Record every material semantic change. Machine translation and language models are drafting aids, not authorities.
