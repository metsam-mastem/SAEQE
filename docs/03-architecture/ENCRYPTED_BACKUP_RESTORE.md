# Encrypted Backup and Restore Baseline

**Document ID:** SAEQE-SEC-BACKUP-0001  
**Version:** 0.1.0  
**Status:** IMPLEMENTED LOCAL SNAPSHOT PRIMITIVE — production lifecycle incomplete

## Implemented

`saeqe_memory.backup` provides:
- SQLite online snapshot using the SQLite backup API.
- AES-256-GCM authenticated encryption using the maintained `cryptography` package.
- Versioned envelope marker and fixed associated data.
- Encrypted artifact checksum and restrictive file permissions.
- Authentication/integrity verification before restore.
- Atomic restore to a temporary file followed by SQLite `integrity_check` and atomic replacement.
- Refusal to overwrite an existing restore target unless explicitly requested.
- Backup-path containment within the configured backup directory.

## Key handling

The backup key is exactly 32 random bytes. It must be provisioned by a secret manager or operating-system key store and passed to `AESGCMBackupCipher` at runtime. Never generate a permanent production key at process startup, commit it, place it in a repository env file, or store it beside the backup. Key rotation and historical key retention require a separate key-management policy.

## Example

```python
import os
from saeqe_memory.backup import AESGCMBackupCipher, SQLiteBackupManager

cipher = AESGCMBackupCipher(bytes.fromhex(os.environ["SAEQE_BACKUP_KEY_HEX"]))
manager = SQLiteBackupManager(
    "./var/saeqe-memory.sqlite3",
    "./var/encrypted-backups",
    cipher,
)
artifact = manager.create_backup()
manager.verify_backup(artifact.path)
# Restore only to a new path unless overwrite is explicitly approved.
manager.restore_backup(artifact.path, "./var/restore-check.sqlite3")
```

## Explicit limitations

- The live SQLite database is not encrypted at rest by this component.
- Backup retention scheduling and automatic pruning are not implemented.
- Deletion in the live database is not yet propagated to historical backup snapshots. Do not claim backup-aware deletion.
- There is no key rotation, KMS/HSM adapter, multi-key restore registry or disaster-recovery drill.
- There is no off-site replication or immutable/WORM backup storage.
- The caller must enforce backup access control, secure filesystem permissions, key custody and restore authorization.

## Verification

Tests cover encrypted snapshot creation, restore consistency, wrong-key rejection, tamper detection, path containment, overwrite protection, checksum generation and restrictive file permissions. Passing tests do not establish production key custody, live-database encryption or a complete retention/deletion lifecycle.
