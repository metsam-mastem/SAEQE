import tempfile
import unittest
from pathlib import Path

from saeqe_memory.session_runtime import (
    SessionAccessDenied, SessionConflict, SessionStore, SessionValidationError,
)


class SessionStoreTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.store = SessionStore(Path(self.temp.name) / "sessions.sqlite3")
        self.store.initialize()
        self.grant = {("project", "P-1")}

    def tearDown(self):
        self.temp.cleanup()

    def test_create_and_restore_versioned_session(self):
        created = self.store.create_session(
            scope=("project", "P-1"), allowed_scopes=self.grant,
            next_action="Run integration tests", context_packet_id="CTX-1",
            checkpoint={"completed": ["design"]},
        )
        restored = self.store.get_session(created["session_id"], allowed_scopes=self.grant)
        self.assertEqual(restored["version"], 1)
        self.assertEqual(restored["context_packet_id"], "CTX-1")
        self.assertEqual(restored["checkpoint"]["completed"], ["design"])

    def test_checkpoint_advances_version_and_persists_next_action(self):
        created = self.store.create_session(
            scope=("project", "P-1"), allowed_scopes=self.grant, next_action="Start",
        )
        updated = self.store.checkpoint(
            created["session_id"], allowed_scopes=self.grant, expected_version=1,
            state="active", next_action="Resume at test suite", checkpoint={"step": 2},
        )
        self.assertEqual(updated["version"], 2)
        self.assertEqual(updated["state"], "active")
        self.assertEqual(updated["next_action"], "Resume at test suite")

    def test_stale_checkpoint_is_rejected(self):
        created = self.store.create_session(
            scope=("project", "P-1"), allowed_scopes=self.grant, next_action="Start",
        )
        self.store.checkpoint(
            created["session_id"], allowed_scopes=self.grant, expected_version=1,
            state="active", next_action="Continue",
        )
        with self.assertRaises(SessionConflict):
            self.store.checkpoint(
                created["session_id"], allowed_scopes=self.grant, expected_version=1,
                state="paused", next_action="Stale write",
            )

    def test_invalid_state_transition_is_rejected(self):
        created = self.store.create_session(
            scope=("project", "P-1"), allowed_scopes=self.grant, next_action="Start",
        )
        with self.assertRaises(SessionConflict):
            self.store.checkpoint(
                created["session_id"], allowed_scopes=self.grant, expected_version=1,
                state="completed", next_action="Cannot skip active execution",
            )

    def test_cross_scope_read_and_checkpoint_are_denied(self):
        created = self.store.create_session(
            scope=("project", "P-1"), allowed_scopes=self.grant, next_action="Start",
        )
        with self.assertRaises(SessionAccessDenied):
            self.store.get_session(created["session_id"], allowed_scopes={("project", "P-2")})
        with self.assertRaises(SessionAccessDenied):
            self.store.checkpoint(
                created["session_id"], allowed_scopes={("project", "P-2")},
                expected_version=1, state="active", next_action="Unauthorized",
            )

    def test_completed_session_cannot_be_reactivated(self):
        created = self.store.create_session(
            scope=("project", "P-1"), allowed_scopes=self.grant, next_action="Start",
        )
        active = self.store.checkpoint(
            created["session_id"], allowed_scopes=self.grant, expected_version=1,
            state="active", next_action="Finish",
        )
        done = self.store.checkpoint(
            created["session_id"], allowed_scopes=self.grant, expected_version=active["version"],
            state="completed", next_action="No further work",
        )
        with self.assertRaises(SessionConflict):
            self.store.checkpoint(
                created["session_id"], allowed_scopes=self.grant, expected_version=done["version"],
                state="active", next_action="Reopen",
            )

    def test_empty_next_action_is_rejected(self):
        with self.assertRaises(SessionValidationError):
            self.store.create_session(
                scope=("project", "P-1"), allowed_scopes=self.grant, next_action=" ",
            )


if __name__ == "__main__":
    unittest.main()
