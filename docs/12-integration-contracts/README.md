# Federated Integration Contracts

**Document ID:** SAEQE-DOC-FIC-0001  
**Version:** 1.0.0  
**Status:** IMPLEMENTATION BASELINE — review required

## Purpose

This package defines the minimum machine-readable boundary for independently governed SAEQE constituent repositories. It does not merge repositories, grant access, or imply that an adapter or runtime exists.

## Contract set

| Contract | Schema | Purpose |
|---|---|---|
| Constituent manifest | `schemas/constituent-manifest-1.0.schema.json` | Identity, ownership, lifecycle and authority |
| Capability manifest | `schemas/capability-manifest-1.0.schema.json` | Declared capability, interface and operational constraints |
| Evidence record | `schemas/evidence-record-1.0.schema.json` | Traceable verification or validation evidence |
| Integration envelope | `schemas/integration-envelope-1.0.schema.json` | Versioned message/task exchange across boundaries |

Examples are under `examples/`. They are synthetic fixtures and do not claim that any real repository has deployed the represented interface.

## Normative rules

1. A repository remains authoritative for its own source, releases and domain data.
2. A manifest is a declaration, not proof of implementation or conformance.
3. Every cross-system exchange identifies producer, consumer, contract version, correlation ID and data classification.
4. Unknown or absent capability is not interpreted as permission.
5. Evidence records identify the exact subject, method, result, timestamp and immutable evidence reference or digest.
6. Breaking changes require a new major contract version. Additive optional fields may use a minor version; editorial-only changes use a patch version.
7. Consumers must reject unsupported major versions and must not silently coerce unknown enum values.
8. No secrets, access tokens, private conversation exports or unnecessary personal data belong in manifests or fixtures.

## Validation

Schemas use JSON Schema Draft 2020-12. Validate every example against its corresponding schema in CI. Schema validity does not establish semantic truth, security approval, legal rights or runtime interoperability.

## Addressing

Use stable opaque identifiers, not display names, as graph and contract keys. Recommended pattern:

- Repository: `repo:<owner>/<repository>`
- Capability: `cap:<repository-id>/<capability-slug>`
- Evidence: `evidence:<repository-id>/<evidence-id>`
- Contract: `contract:saeqe/<contract-name>@<major>`

Identifiers are case-sensitive unless a specific URI scheme defines otherwise. Renames require an alias/redirect record; never recycle retired identifiers.

## Lifecycle

`DRAFT → PROPOSED → REVIEWED → ACTIVE → DEPRECATED → RETIRED`

Only an explicitly approved contract may be marked ACTIVE. This baseline package remains review-required until its CI validation and owner review are complete.
