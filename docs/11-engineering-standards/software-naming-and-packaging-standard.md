# Software Naming and Packaging Standard

**Document ID:** SAEQE-DOC-PKG-0001  
**Version:** 1.0.0  
**Status:** PROPOSED BASELINE  
**Applies to:** Source code, libraries, services, agents, plugins, APIs, schemas, containers and release artifacts

## 1. Goals

Packages must be identifiable, reproducible, secure, installable, inspectable and independently versionable. A package is a delivery unit, not merely a folder or archive.

## 2. Naming layers

| Layer | Convention | Example |
|---|---|---|
| Product identity | Registered brand/capability name | SAEQE Knowledge |
| Repository | lowercase kebab-case | saeqe-knowledge |
| Package/distribution | Ecosystem-native convention | `saeqe-knowledge` |
| Import/module | Language-native, stable | `saeqe_knowledge` |
| Service/container | lowercase kebab-case | `saeqe-knowledge-api` |
| API operation | resource-oriented, explicit | `POST /v1/knowledge/sources` |
| Schema | stable semantic name | `source-record.schema.json` |
| Environment variable | uppercase snake case with prefix | `SAEQE_LOG_LEVEL` |
| Config key | lowercase snake or ecosystem convention | `request_timeout_seconds` |
| CLI command | short, unambiguous | `saeqe knowledge inspect` |

Do not force one casing convention across ecosystems. Follow the language/package manager's official rules and record deviations.

## 3. Package boundaries

A package should have one coherent responsibility and a clear owner; expose a small documented public interface; separate runtime and development dependencies; declare supported platforms and runtimes; avoid circular dependencies and hidden installation-time network execution; include license and third-party notices; provide tests and reproducible build instructions; and define compatibility and deprecation policy.

Do not create a package for every class or directory. Split when independent ownership, deployment, reuse, security boundary or release cadence justifies it.

## 4. Versioning

Use Semantic Versioning (MAJOR.MINOR.PATCH) for public software APIs where its compatibility assumptions apply. MAJOR denotes incompatible public change; MINOR denotes backward-compatible capability addition; PATCH denotes backward-compatible fix. A version number alone is not proof of quality or compatibility.

For models, datasets, hardware and documents, define a domain-appropriate version scheme. Do not imply SemVer compatibility without justification.

## 5. Required package metadata

Every releasable package must identify canonical name and package ID; version and release channel; description and intended use; owner; supported runtimes/platforms/architectures; entry points and public interfaces; dependencies and licenses; build inputs; test and security evidence; configuration and environment variables; data handling and network behavior; installation, upgrade, rollback and removal instructions; changelog and support policy.

Use the machine-readable [package manifest schema](package-manifest.schema.json) and [example manifest](package-manifest.example.json) as a proposed minimum metadata contract. The example is illustrative, not a real release.

## 6. Recommended package contents

```text
package-root/
├── README.md
├── LICENSE
├── NOTICE
├── CHANGELOG.md
├── SECURITY.md
├── CONTRIBUTING.md
├── pyproject.toml | package.json | Cargo.toml | go.mod
├── src/
├── tests/
├── docs/
├── examples/
├── schemas/
├── scripts/
└── .github/
```

Language-specific manifests are alternatives, not files that every package must contain. Add a LICENSE only after the project owner selects one.

## 7. Artifact naming

Recommended release artifact form:

```text
<package-name>-<version>-<os>-<architecture>.<extension>
```

Examples: `saeqe-agent-runtime-0.4.0-linux-x86_64.tar.gz` and `saeqe-cli-0.4.0-android-arm64.apk`. Use `any` only when the artifact is genuinely platform-independent. Record build metadata and commit identity as provenance.

## 8. Container packaging

Use a minimal trusted base image and pin by digest for production; run as non-root where feasible; use multi-stage builds; never bake credentials into image layers; declare ports, health checks, volumes and capabilities; generate an SBOM and retain provenance; scan dependencies and images; use immutable deployment digests; keep configuration outside the image; define graceful shutdown, resource limits and rollback.

## 9. Plugin and agent packaging

A plugin/agent package must declare capability ID/version; inputs, outputs and schemas; required permissions and scopes; side effects and external destinations; data classes and retention; human-approval requirements; timeout, retry, rate and budget limits; audit events and failure modes; host/runtime compatibility.

An agent persona is not a permission grant. Capabilities are granted by policy to an execution identity, not by a display name or prompt.

## 10. API and schema compatibility

Version public APIs explicitly. Define required/optional fields, validation, error formats and idempotency behavior. Prefer additive evolution. Define deprecation periods and migration notes. Test old and new clients where compatibility is promised. Keep examples valid against the published schema. Never reuse a field for a different meaning.

## 11. Release package gate

A release is eligible only when build, tests, dependency review, license review, security scan, SBOM/provenance, documentation, installation/upgrade/rollback and artifact checksum are recorded. If a check is not run, mark NOT RUN; do not imply a pass.
