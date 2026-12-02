# Technical Writing and Terminology Handbook

**Document ID:** SAEQE-DOC-WRITE-0001  
**Version:** 1.0.0  
**Status:** PROPOSED BASELINE

## 1. Writing principles

Every technical document should be correct, clear, complete for its purpose, consistent, traceable, maintainable and usable by its intended reader.

Use:
- One principal idea per sentence where practical.
- Explicit actors and actions.
- Concrete nouns and precise verbs.
- Defined terms consistently.
- SI units unless the governing domain requires another unit system.
- Explicit date formats, time zones and numeric precision.
- Tables for structured comparisons and lists for procedures.
- Preconditions, postconditions and expected results for executable instructions.
- Stable references to requirements, interfaces, tests and source evidence.

Avoid:
- Ambiguous pronouns and references such as “it”, “this” or “the above” when multiple targets exist.
- Unexplained acronyms and abbreviations.
- Unbounded terms such as “fast”, “secure”, “robust” or “user-friendly” without measurable criteria.
- Mixing requirement, rationale, design choice and test method in one statement.
- Marketing language in requirements and operating procedures.
- Unverified statements of compliance.

## 2. Requirement writing pattern

Use this pattern:

```text
[ID] The <system/component> shall <observable action or property>
under <defined condition> within <measurable limit>.
```

A requirement must be singular, necessary, feasible, unambiguous, verifiable and traceable. Avoid “should”, “may”, “etc.” and vague qualifiers in mandatory requirements. Define the verification method: test, analysis, inspection or demonstration.

Example (original): `SAEQE-REQ-SEC-0001: The API shall reject an unauthenticated request to a protected resource.`

## 3. Procedure writing pattern

A procedure should state:
1. Purpose and applicability.
2. Required skill or authorization.
3. Tools, materials and protective equipment.
4. Preconditions and system state.
5. Numbered actions in execution order.
6. Expected result after critical actions.
7. Recovery or stop condition.
8. Completion evidence and return-to-service authority.

Do not create steps that require the reader to infer a tool, component, direction, threshold or safe state.

## 4. Terminology record

Use one canonical term per concept. Record:
- Stable term ID.
- Preferred term and definition.
- Domain/bounded context.
- Synonyms, aliases and prohibited variants.
- Language and locale.
- Source and provenance.
- Status and owner.
- First-use expansion for acronyms.
- API/schema identifier, if applicable.

The same word may have different meanings in different bounded contexts. In that case, define context-qualified terms rather than forcing false unification.

## 5. Acronym policy

- Expand an acronym at first use in each independently distributed document.
- Add the acronym to the controlled glossary.
- Do not create an acronym solely to make a product name appear technical.
- Do not reuse an acronym with a different meaning.
- Keep official standard names and issue numbers exact.
- Mark unresolved expansions as unresolved; never reverse-engineer a guessed expansion.

## 6. Persian and English

SAEQE may use Persian, English and Latin identifiers. These layers must remain aligned:
- English technical identifiers remain stable and machine-readable.
- Persian explanations must preserve the technical meaning.
- A Persian translation is not an official ASD-STE100 translation.
- STE conformity claims apply only to the applicable English text and approved process.
- Maintain separate Persian terminology and writing rules rather than translating English grammar rules literally.

## 7. AI and translation review

Use a source-first workflow: approved source → terminology lock → draft → language review → technical review → safety/legal review where applicable → release. Record every material semantic change. Machine translation and language models are drafting aids, not authorities.
