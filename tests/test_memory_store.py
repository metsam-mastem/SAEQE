import json
import tempfile
import unittest
from pathlib import Path

from saeqe_memory import MemoryStore, AccessDenied, RecordNotFound, ValidationError


def record(record_id="MEM-1", scope_kind="project", scope_id="PRJ-1", statement="Use evidence"):
    return {
        "record_id": record_id,
        "record_type": "requirement",
        "scope": {"kind": scope_kind, "id": scope_id},
        "statement": statement,
        "epistemic_status": "confirmed",
        "lifecycle_status": "active",
        "provenance": [{
            "source_type": "user_instruction",
            "source_id": "test-source",
            "observed_at": "2026-12-02T10:00:00Z"
        }],
        "created_at": "2026-12-02T10:00:00Z",
        "updated_at": "2026-12-02T10:00:00Z"
    }


class MemoryStoreTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.store = MemoryStore(Path(self.temp.name) / "memory.sqlite3")
        self.store.initialize()

    def tearDown(self):
        self.temp.cleanup()

    def test_create_and_read_record_with_authorized_scope(self):
        self.store.put(record(), allowed_scopes={("project", "PRJ-1")})
        self.assertEqual(self.store.get("MEM-1", allowed_scopes={("project", "PRJ-1")})["statement"], "Use evidence")

    def test_reject_cross_project_read(self):
        self.store.put(record(), allowed_scopes={("project", "PRJ-1")})
        with self.assertRaises(AccessDenied):
            self.store.get("MEM-1", allowed_scopes={("project", "PRJ-2")})

    def test_reject_cross_project_write(self):
        with self.assertRaises(AccessDenied):
            self.store.put(record(), allowed_scopes={("project", "PRJ-2")})

    def test_reject_untrusted_or_invalid_record_shape(self):
        invalid = record()
        invalid["unapproved_field"] = "leak"
        with self.assertRaises(ValidationError):
            self.store.put(invalid, allowed_scopes={("project", "PRJ-1")})

    def test_search_is_scoped(self):
        self.store.put(record("MEM-1", "project", "PRJ-1", "alpha evidence"), allowed_scopes={("project", "PRJ-1")})
        self.store.put(record("MEM-2", "project", "PRJ-2", "alpha evidence"), allowed_scopes={("project", "PRJ-2")})
        results = self.store.search("alpha", allowed_scopes={("project", "PRJ-1")})
        self.assertEqual([item["record_id"] for item in results], ["MEM-1"])

    def test_update_cannot_move_record_between_scopes(self):
        self.store.put(record(), allowed_scopes={("project", "PRJ-1")})
        moved = record(scope_kind="project", scope_id="PRJ-2")
        with self.assertRaises(AccessDenied):
            self.store.put(moved, allowed_scopes={("project", "PRJ-1"), ("project", "PRJ-2")})

    def test_delete_is_authorized_and_audited_without_content(self):
        self.store.put(record(), allowed_scopes={("project", "PRJ-1")})
        self.store.delete("MEM-1", allowed_scopes={("project", "PRJ-1")}, actor_id="tester")
        with self.assertRaises(RecordNotFound):
            self.store.get("MEM-1", allowed_scopes={("project", "PRJ-1")})
        events = self.store.audit_events()
        self.assertEqual(events[-1]["action"], "delete")
        self.assertNotIn("statement", json.dumps(events[-1]))

    def test_export_contains_only_authorized_records(self):
        self.store.put(record("MEM-1", "project", "PRJ-1"), allowed_scopes={("project", "PRJ-1")})
        self.store.put(record("MEM-2", "project", "PRJ-2"), allowed_scopes={("project", "PRJ-2")})
        exported = self.store.export_records(allowed_scopes={("project", "PRJ-1")})
        self.assertEqual([item["record_id"] for item in exported], ["MEM-1"])

    def test_context_packet_only_includes_authorized_active_records(self):
        self.store.put(record("MEM-1", "project", "PRJ-1", "resume design"), allowed_scopes={("project", "PRJ-1")})
        self.store.put(record("MEM-2", "project", "PRJ-2", "private other project"), allowed_scopes={("project", "PRJ-2")})
        packet = self.store.build_context_packet(
            allowed_scopes={("project", "PRJ-1")},
            next_action="Continue the PRJ-1 design task"
        )
        self.assertEqual(packet["next_action"], "Continue the PRJ-1 design task")
        self.assertEqual(packet["record_ids"], ["MEM-1"])

    def test_global_scope_requires_explicit_grant(self):
        with self.assertRaises(AccessDenied):
            self.store.put(record("MEM-G", "global", "USER-1"), allowed_scopes={("project", "PRJ-1")})
        self.store.put(record("MEM-G", "global", "USER-1"), allowed_scopes={("global", "USER-1")})


if __name__ == "__main__":
    unittest.main()
