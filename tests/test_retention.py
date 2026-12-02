import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from saeqe_memory import MemoryPrincipal, MemoryService, MemoryStore
from saeqe_memory.retention import RetentionError, RetentionManager


class Authorizer:
    def scopes_for(self, principal):
        return {("project", "P-1")} if principal.subject_id == "owner" else set()


class RetentionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.store = MemoryStore(Path(self.temp.name) / "memory.sqlite3")
        self.store.initialize()
        self.service = MemoryService(self.store, Authorizer())
        self.principal = MemoryPrincipal("owner")
        self.now = datetime(2026, 12, 2, tzinfo=timezone.utc)

    def tearDown(self):
        self.temp.cleanup()

    def add_record(self, record_id, created, updated=None, record_type="note"):
        stamp = updated or created
        record = {
            "record_id": record_id, "record_type": record_type,
            "scope": {"kind": "project", "id": "P-1"},
            "statement": record_id, "epistemic_status": "confirmed",
            "lifecycle_status": "active",
            "provenance": [{"source_type": "user_instruction", "source_id": "test", "observed_at": created}],
            "created_at": created, "updated_at": stamp,
        }
        self.service.put_record(self.principal, record)

    def manager(self, invalidator=None):
        return RetentionManager(self.service, retention_seconds_by_type={"note": 60},
                                backup_invalidator=invalidator, clock=lambda: self.now)

    def test_preview_identifies_expired_records_and_skips_unruled_types(self):
        self.add_record("expired", "2026-12-01T00:00:00+00:00")
        self.add_record("no-rule", "2026-12-01T00:00:00+00:00", record_type="fact")
        plan = self.manager().preview(self.principal)
        self.assertEqual(plan["eligible_count"], 1)
        self.assertEqual(plan["eligible"][0]["record_id"], "expired")
        self.assertEqual(plan["skipped"][0]["reason"], "no_retention_rule")

    def test_dry_run_never_deletes_records(self):
        self.add_record("expired", "2026-12-01T00:00:00+00:00")
        result = self.manager().purge(self.principal)
        self.assertTrue(result["dry_run"])
        self.assertEqual(self.service.get_record(self.principal, "expired")["record_id"], "expired")

    def test_destructive_purge_requires_backup_invalidation(self):
        self.add_record("expired", "2026-12-01T00:00:00+00:00")
        with self.assertRaises(RetentionError):
            self.manager().purge(self.principal, execute=True)

    def test_purge_invalidates_backups_then_deletes_expired_record(self):
        self.add_record("expired", "2026-12-01T00:00:00+00:00")
        calls = []
        result = self.manager(lambda: calls.append("invalidated")).purge(self.principal, execute=True)
        self.assertEqual(calls, ["invalidated"])
        self.assertEqual(result["deleted"], ["expired"])
        self.assertEqual(result["changed_or_missing"], [])

    def test_concurrent_update_after_preview_is_not_deleted(self):
        self.add_record("expired", "2026-12-01T00:00:00+00:00")
        def update_during_invalidation():
            record = self.service.get_record(self.principal, "expired")
            record["statement"] = "refreshed"
            record["updated_at"] = "2026-12-02T00:00:00+00:00"
            self.service.put_record(self.principal, record)
        result = self.manager(update_during_invalidation).purge(self.principal, execute=True)
        self.assertEqual(result["deleted"], [])
        self.assertEqual(result["changed_or_missing"], ["expired"])
        self.assertEqual(self.service.get_record(self.principal, "expired")["statement"], "refreshed")

    def test_retention_rules_reject_non_positive_periods(self):
        with self.assertRaises(ValueError):
            RetentionManager(self.service, retention_seconds_by_type={"note": 0})


if __name__ == "__main__":
    unittest.main()
