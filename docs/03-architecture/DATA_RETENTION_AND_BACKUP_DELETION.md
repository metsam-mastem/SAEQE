# Data Retention and Backup-Aware Deletion

**Document ID:** SAEQE-SEC-RET-0001  
**Version:** 0.1.0  
**Status:** LOCAL RETENTION EXECUTION BASELINE — production lifecycle incomplete

## Implemented

- Explicit retention periods are configured per record type; no implicit global default exists.
- Preview reports eligible records and records that cannot be evaluated because no rule or valid timezone-aware timestamp exists.
- Dry-run is the default. Destructive purge requires `execute=True`.
- Before purge, the configured backup invalidator is mandatory. The supplied `SQLiteBackupManager.invalidate_all()` removes all encrypted snapshots in its configured local backup directory.
- Record deletion uses an immediate SQLite transaction and compares the current `updated_at` against the previewed value. Concurrently changed records are not deleted.
- Deletion writes a content-minimized audit event and invalidates dependent context packets.

## Example

```python
from saeqe_memory.backup import AESGCMBackupCipher, SQLiteBackupManager
from saeqe_memory.retention import RetentionManager

backups = SQLiteBackupManager(database_path, backup_directory, cipher)
retention = RetentionManager(
    memory_service,
    retention_seconds_by_type={"note": 90 * 86400, "task_context": 30 * 86400},
    backup_invalidator=backups.invalidate_all,
)
plan = retention.preview(verified_principal)
# Inspect and approve the plan before any destructive action.
result = retention.purge(verified_principal, execute=True)
```

## Safety requirements

- Configure rules only after purpose, legal basis, business need and user-visible retention commitments are reviewed.
- The backup invalidator must cover every backup location and replica that may contain the affected records. The built-in method only invalidates one configured local directory; it cannot discover off-site copies.
- Do not execute purge if backups, exports, replicas, caches or external processors are outside the invalidation workflow.
- Run a fresh backup after purge and verify restore before resuming backup service.
- A record without a rule is retained and reported as skipped; no guessed retention period is applied.
- Legal holds and regulatory exceptions require an explicit policy extension before production use.

## Remaining limitations

- The live SQLite database remains plaintext at rest.
- The built-in invalidator only knows one local backup directory; no off-site replication, object storage, immutable backup or KMS/HSM integration exists.
- No retention scheduler, approval workflow, legal-hold model or automated export/cache/replica deletion exists.
- This is not a legal compliance certification. Production retention policy requires jurisdiction- and purpose-specific review.
