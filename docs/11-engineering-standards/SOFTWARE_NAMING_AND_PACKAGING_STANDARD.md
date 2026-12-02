# Software Naming and Packaging Standard

**Document ID:** SAEQE-DOC-PKG-0001  
**Version:** 1.0.0  
**Status:** PROPOSED BASELINE  
**Applies to:** Source code, libraries, services, agents, plugins, APIs, schemas, containers and release artifacts

## 1. Goals

Packages must be identifiable, reproducible, secure, installable, inspectable and independently versionable. A package is a delivery unit, not merely a folder or archive.

## 2. Naming layers

Keep these names separate:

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

Do not force a single casing convention across ecosystems. Follow the language/package manager's official rules and record deviations.

## 3. Package boundaries

A package should:
- Have one coherent responsibility and a clear owner.
- Expose a small, documented public interface.
- Keep internal implementation private where the ecosystem supports it.
- Declare runtime and development dependencies separately.
- Declare supported platform and runtime versions.
- Avoid circular dependencies.
- Avoid hidden network access or installation-time execution unless explicitly required and disclosed.
- Include license and third-party notices.
- Provide tests and a reproducible build.
- Define deprecation and compatibility policy for public interfaces.

Do not create a package for every class or directory. Split when independent ownership, deployment, reuse, security boundary or release cadence justifies it.

## 4. Versioning

Use Semantic Versioning (MAJOR.MINOR.PATCH) for public software APIs where its compatibility assumptions apply:

- MAJOR: incompatible public API or behavior change.
- MINOR: backward-compatible capability addition.
- PATCH: backward-compatible fix.

Pre-release identifiers may be used for development builds. A version number alone is not proof of quality or compatibility. Pin dependencies for reproducible builds and maintain an explicit upgrade policy.

For non-SemVer artifacts (models, datasets, hardware, documents), define a domain-appropriate version scheme and never imply SemVer compatibility without justification.

## 5. Required package metadata

Every releasable package must identify:
- Canonical name and package identifier.
- Version and release channel.
- Description and intended use.
- Maintainer/owner.
- Supported runtimes, platforms and architectures.
- Entry points and public interfaces.
- Dependencies and licenses.
- Build instructions and reproducibility inputs.
- Test and security evidence.
- Configuration and environment variables.
- Data handling and network behavior.
- Installation, upgrade, rollback and removal instructions.
- Changelog and support policy.

## 6. Recommended package contents

Adapt this layout to the ecosystem; do not create empty files solely to match a template.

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

Language-specific manifests are alternatives, not files that every package must contain. A LICENSE file must only be added after the project owner selects a license.

## 7. Artifact naming

Recommended release artifact form:

```text
<package-name>-<version>-<os>-<architecture>.<extension>
```

Examples:
- `saeqe-agent-runtime-0.4.0-linux-x86_64.tar.gz`
- `saeqe-cli-0.4.0-android-arm64.apk`

Use `any` only when the artifact is genuinely platform-independent. Include build metadata or commit identity in provenance, not as an undocumented substitute for version.

## 8. Container packaging

- Use a minimal trusted base image and pin by digest for production releases.
- Run as a non-root user where feasible.
- Use multi-stage builds to exclude compilers and build secrets from runtime images.
- Never bake credentials into image layers.
- Declare exposed ports, health checks, volumes and required capabilities.
- Generate an SBOM and retain image provenance.
- Scan dependencies and images; document exceptions.
- Use immutable tags or digests for deployment.
- Keep configuration outside the image.
- Define graceful shutdown, resource limits and rollback.

## 9. Plugin and agent packaging

A plugin/agent package must declare:
- Capability ID and version.
- Inputs, outputs and schemas.
- Required permissions and scopes.
- Side effects and external destinations.
- Data classes accessed and retention behavior.
- Human-approval requirements.
- Timeout, retry, rate and budget limits.
- Audit events and failure modes.
- Compatibility with host/runtime versions.

An agent persona is not a permission grant. Capabilities are granted by policy to an execution identity, not by a display name or prompt.

## 10. API and schema compatibility

- Version public APIs explicitly.
- Define required/optional fields, validation, error formats and idempotency behavior.
- Prefer additive evolution.
- Define deprecation periods and migration notes.
- Test old and new clients where compatibility is promised.
- Keep examples valid against the published schema.
- Never reuse a field for a different meaning.

## 11. Release package gate

A release is eligible only when build, tests, dependency review, license review, security scan, SBOM/provenance, documentation, installation/upgrade/rollback and artifact checksum are recorded. If a check is not run, mark NOT RUN; do not imply a pass.
