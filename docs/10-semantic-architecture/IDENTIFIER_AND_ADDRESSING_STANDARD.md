# Identifier and Addressing Standard

**Document ID:** SAEQE-DOC-ADR-0001  
**Version:** 0.1.0  
**Status:** PROPOSED — compatible extension to existing SAEQE naming baseline.

## 1. Addressing principles

Every object needs a stable identity, a human-readable label and a resolvable location. These are separate fields. A path is not an ID; a title is not a version; a repository name is not proof of ownership.

## 2. Canonical address pattern

```text
saeqe://<system>/<domain>/<object-type>/<object-id>?version=<version>
```

Examples (illustrative, not claims that these objects exist):
- `saeqe://ekta/engineering/article/EKTA-KNW-000123?version=1.0.0`
- `saeqe://kaavaak/aerospace/source/KAAVAAK-SRC-000042?version=1.0.0`
- `saeqe://saeqe/continuity/thread/SAEQE-THR-000018?version=1.0.0`
- `saeqe://haad3/incident/case/HAA-D-3-INC-000007?version=0.1.0`

The URI scheme is a proposed logical addressing convention. It is not a deployed resolver or API.

## 3. Repository path rules

- Use lowercase kebab-case for new directory and file names.
- Use stable, descriptive English path segments; Persian terms belong in titles/glossaries and UI labels unless a repository explicitly adopts Unicode paths.
- Do not mass-rename existing files. Create redirects or compatibility links only when supported and tested.
- Keep one README at each navigational boundary.
- Keep machine-readable registries under `registry/`, schemas under `schemas/`, fixtures under `fixtures/`, and generated views under `generated/` only when these directories exist and have documented ownership.
- Avoid deep nesting beyond the point where navigation improves; every directory must have a defined purpose.

## 4. Identifier grammar

Use the existing SAEQE identifier family as the root:

```text
SAEQE-<CLASS>-<DOMAIN>-<NNNN>
```

Classes include DOC, REQ, CI, IF, DATA, API, TST, VVP, TR, ADR, DEC and ECR. Domain codes include SYS, SW, DATA, API, SEC, ID, CTX, MEM, AI, UX, OPS, TST and GOV. New codes require registry approval.

For constituent systems, retain the constituent's own namespace. Do not issue SAEQE IDs as if they were native EKTA, KAAVAAK, GTC or other repository IDs. Cross-system mappings belong in the SAEQE integration registry.

## 5. Document numbering and filenames

- Controlled document ID is immutable.
- Filename is lowercase kebab-case and describes content.
- Title is readable and stable.
- Version follows MAJOR.MINOR.PATCH for the document baseline.
- Status is a separate lifecycle field.
- Superseded documents remain accessible with a supersession pointer.

## 6. GitHub navigation map

The repository root README is the entry point. The `docs/09-system-of-systems/` folder governs federation and integration. The `docs/10-semantic-architecture/` folder governs semantic vocabulary, taxonomy, graph and addressing. Product-local documents remain in their existing domain folders. Do not duplicate the full source of truth; link to it.

## 7. Validation rules

Future automated checks should validate:
1. Unique IDs across controlled registries.
2. Valid system/domain/object-type segments.
3. Existing target repository and path.
4. Version and lifecycle metadata.
5. No broken internal links.
6. No alias collision or unregistered acronym.
7. Every cross-system reference has an interface/ownership record.
