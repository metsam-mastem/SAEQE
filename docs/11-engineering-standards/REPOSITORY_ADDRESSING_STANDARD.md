# Repository Addressing and Information Architecture Standard

**Document ID:** SAEQE-DOC-ADDR-0001  
**Version:** 1.0.0  
**Status:** PROPOSED BASELINE  
**Owner:** SAEQE project owner  
**Applies to:** SAEQE repository and explicitly governed constituent-system references

## 1. Purpose

Define how people and tools locate, identify, classify and navigate every controlled repository item. An identifier, path, title, version, URI and display label are different data. Do not use one as a substitute for another.

## 2. Address model

Use four distinct layers:

1. **Identity:** immutable identifier, e.g. `SAEQE-DOC-ADDR-0001`.
2. **Location:** repository-relative path, e.g. `docs/11-engineering-standards/REPOSITORY_ADDRESSING_STANDARD.md`.
3. **Version:** document or artifact version, e.g. `1.0.0`.
4. **Lifecycle:** DRAFT, IN_REVIEW, APPROVED, RELEASED, RETIRED.

For cross-system knowledge objects, the proposed logical URI form is:

```text
saeqe://<system>/<bounded-context>/<object-type>/<stable-id>?version=<version>
```

Example (illustrative only): `saeqe://saeqe/knowledge/source/SRC-000042?version=1.0.0`.

The URI is a logical address proposal. It is not a deployed resolver, API endpoint or guarantee that the referenced object exists.

## 3. Repository layout

Use numbered top-level documentation domains where an ordered reading path is useful. Each directory must have one clear responsibility and an entry-point README when it contains multiple controlled artifacts.

Recommended roles:

- `docs/01-foundation/`: charter, principles, governance and decisions.
- `docs/02-governance/`: project control, context, task and approval records.
- `docs/03-architecture/`: product architecture, requirements, data and API contracts.
- `docs/04-brand/`: identity, design and brand assets.
- `docs/05-business/`: market, value and validation.
- `docs/06-knowledge/`: knowledge model and glossary.
- `docs/07-delivery/`: roadmap, release and delivery evidence.
- `docs/08-decisions/`: architecture and strategic decisions.
- `docs/09-system-of-systems/`: constituent systems and federation.
- `docs/10-semantic-architecture/`: semantic ontology, taxonomy and graph navigation.
- `docs/11-engineering-standards/`: engineering standards and implementation handbooks.

These roles extend the current repository map; they do not authorize a mass move of existing files.

## 4. File and directory path rules

- New directory and file paths use lowercase ASCII kebab-case.
- Use `README.md` as a directory entry point.
- Use descriptive names. Avoid unexplained abbreviations, dates as identity, and decorative symbols.
- Prefer one canonical source document and links over duplicated copies.
- Keep source, generated output, fixtures, schemas and release packages separate.
- Keep generated content out of source directories unless its generation and ownership are documented.
- Avoid excessive nesting. A directory must represent a meaningful navigation or ownership boundary.
- Do not rename an established path without link-impact analysis, a migration record and a verified replacement path.
- Use relative links for repository-local documents.

## 5. Stable identifiers

Use the existing identifier grammar and register. A typical SAEQE identifier is:

```text
SAEQE-<CLASS>-<DOMAIN>-<NNNN>
```

Examples: `SAEQE-DOC-ADDR-0001`, `SAEQE-REQ-KNW-0007`, `SAEQE-API-AGT-0002`.

Rules:
- Allocate IDs from a controlled register.
- IDs are immutable and never recycled.
- IDs are uppercase ASCII and hyphen-separated.
- Do not encode mutable status or version into the ID.
- Do not infer owner, implementation status or maturity from an ID.
- Constituent systems retain their own namespaces. Cross-system mappings require an explicit integration record.

## 6. Document metadata

A controlled document should state:
- Document ID and title.
- Version and lifecycle status.
- Epistemic status: CONFIRMED, PROPOSED, ASSUMPTION, UNKNOWN, BLOCKED or SUPERSEDED.
- Owner and approval authority.
- Creation/review date.
- Scope, applicability and exclusions.
- Related requirements, interfaces, decisions and configuration items.
- References and evidence.
- Revision history.

## 7. Cross-reference integrity

A cross-reference should resolve to a canonical artifact and, where applicable, identify the target system, owner, version and lifecycle. External references should use the publisher's canonical URL. Record the date on which a mutable web source was checked.

## 8. Validation requirements

Automated validation should check:
- Local Markdown links resolve.
- Document IDs are unique.
- Required metadata exists.
- Paths follow the naming convention.
- Registry references resolve.
- Superseded items point to their successor.
- Cross-system references have an owner and contract.
- No credentials or private data are committed.

A passing link check does not prove technical correctness, standards conformity or approval.
