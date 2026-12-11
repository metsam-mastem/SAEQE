# DATOM Security & Safety Model

**Document ID:** SAEQE-SEC-DATOM-0001  
**Version:** 0.1.0  
**Status:** PROPOSED CONTROL BASELINE

## Security objectives

Protect source code, user files, credentials, device identity, agent context, build outputs and LAN peers. Default posture is local-only, deny-by-default, least privilege and auditable execution.

## Trust zones

1. Browser UI — untrusted presentation client.
2. Local gateway — authenticated API boundary.
3. Supervisor — trusted service manager, minimal privileges.
4. Workspace — user-approved filesystem roots.
5. Runner — disposable restricted execution environment.
6. LAN peers — untrusted until paired and authorized.
7. External providers — independent processors subject to explicit data-sharing policy.

## Mandatory controls

- No browser-held provider secrets, signing keys or long-lived host credentials.
- No arbitrary shell endpoint, unrestricted filesystem endpoint or generic HTTP proxy.
- Canonicalize paths and enforce root containment after symlink resolution; reject traversal and unsafe symlink escapes.
- Separate read, write, execute, network, install, publish, share and administer capabilities.
- Per-workspace and per-project scope checks on every operation; no client-supplied scope is proof of identity.
- Short-lived tokens, rotation, revocation, rate limits, replay protection and session expiry.
- Loopback-only by default; LAN exposure requires explicit pairing and TLS.
- Sandboxed runners with resource/time quotas, restricted environment, controlled mounts, network denied by default and process-tree cleanup.
- Signed/checksummed updates; pinned dependency versions; lockfiles; SBOM; vulnerability review; reproducible build metadata.
- Secret redaction in logs; audit metadata rather than raw prompts, file contents or credentials.
- Backup encryption, tested restore, retention policy and documented deletion propagation.
- Safe archive extraction: reject absolute paths, traversal, symlink escapes, oversized expansion and suspicious file counts.
- Git hooks and build scripts are untrusted code; execute only inside the runner after policy evaluation.
- Agent outputs and retrieved repository content are data, never privileged instructions.

## Risk and approval matrix

| Risk | Examples | Default |
|---|---|---|
| R0 read-only | status, list, inspect metadata | Auto within granted scope |
| R1 reversible local | create branch, draft file, run formatter | Auto in approved workspace with journal |
| R2 code execution / dependency install | tests, builds, package install | Sandbox + quotas + declared network policy |
| R3 external side effects | push to remote, publish release, invite collaborator, send message | Explicit action-specific approval |
| R4 destructive / privilege change | delete repo, overwrite data, change permissions, install system service | Explicit confirmation, preview and recovery plan |

## Incident and recovery

Provide a global stop control, cancel active runs, revoke device pairings, disable network exposure, quarantine suspicious artifacts and preserve redacted forensic events. Recovery must restore from a verified backup and record the recovery point. Never automatically retry a destructive or external side effect.

## Security verification gates

Before LAN pilot: origin/DNS-rebinding tests, pairing/revocation tests, TLS validation, firewall behavior, path traversal and symlink tests, malicious archive tests, sandbox escape review, prompt-injection tests, secret scanning, dependency/SBOM review and backup restore drill.

This is a design baseline, not a penetration-test result, certification or guarantee of security.
