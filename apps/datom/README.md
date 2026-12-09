# DATOM

DATOM is the local-first workspace and execution environment inside SAEQE.

- Product authority: SAEQE
- Agent/mission runtime: NEXUS
- Canonical identity, memory, policy and audit: SAEQE Core / Knowledge / Governance
- DATOM responsibility: host discovery, workspace and Git operations, local tools, workflow execution, device pairing and developer experience.

The first UI prototype is in `web/index.html`. It is a static preview and does not perform privileged host operations. A separate native host runtime and authenticated gateway are required for installation, Git, process execution, LAN sharing and toolchain management.

See:
- [Local Workspace Architecture](../../docs/03-architecture/DATOM_LOCAL_WORKSPACE_ARCHITECTURE.md)
- [Security Model](../../docs/03-architecture/DATOM_SECURITY_MODEL.md)
- [Delivery Roadmap](../../docs/07-delivery/DATOM_ROADMAP.md)
