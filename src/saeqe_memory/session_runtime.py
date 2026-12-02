"""Versioned, exact-scope session checkpoints for SAEQE task resumption.

This is a local persistence primitive. A trusted host must authenticate the caller
and supply exact scope grants before invoking it; this module is not an identity API.
"""
from __future__ import annotations

import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable
from uuid import uuid4


class SessionRuntimeError(Exception):
    """Base error for session persistence."""


class SessionAccessDenied(SessionRuntimeError):
    """The caller lacks the exact owning scope grant."""


class SessionNotFound(SessionRuntimeError):
    """The requested session does not exist."""


class SessionConflict(SessionRuntimeError):
    """The expected version is stale or a transition is invalid."""


class SessionValidationError(SessionRuntimeError):
    """The session input is invalid."""


_STATES = {"created", "active", "paused", "blocked", "completed"}
_TRANSITIONS = {
    "created": {"active", "blocked", "completed"},
    "active": {"paused", "blocked", "completed"},
    "paused": {"active", "blocked", "completed"},
    "blocked": {"active", "paused", "completed"},
    "completed": set(),
}


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _authorize(scope: tuple[str, str], grants: Iterable[tuple[str, str]]) -> None:
    if scope not in set(grants):
        raise SessionAccessDenied(f"no grant for scope {scope[0]}:{scope[1]}")


class SessionStore:
    """SQLite session state machine with optimistic version checks and exact scopes."""

    def __init__(self, database_path: str | Path):
        self.database_path = str(database_path)

    def _connect(self) -> sqlite3.Connection:
        db = sqlite3.connect(self.database_path)
        db.row_factory = sqlite3.Row
        return db

    def initialize(self) -> None:
        Path(self.database_path).parent.mkdir(parents=True, exist_ok=True)
        with self._connect() as db:
            db.execute("""
                CREATE TABLE IF NOT EXISTS task_sessions (
                    session_id TEXT PRIMARY KEY,
                    scope_kind TEXT NOT NULL,
                    scope_id TEXT NOT NULL,
                    state TEXT NOT NULL,
                    version INTEGER NOT NULL,
                    context_packet_id TEXT,
                    next_action TEXT NOT NULL,
                    checkpoint_json TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                )
            """)
            db.execute("""
                CREATE INDEX IF NOT EXISTS idx_task_sessions_scope
                ON task_sessions(scope_kind, scope_id, updated_at)
            """)

    @staticmethod
    def _decode(row: sqlite3.Row) -> dict[str, Any]:
        return {
            "session_id": row["session_id"],
            "scope": {"kind": row["scope_kind"], "id": row["scope_id"]},
            "state": row["state"],
            "version": row["version"],
            "context_packet_id": row["context_packet_id"],
            "next_action": row["next_action"],
            "checkpoint": json.loads(row["checkpoint_json"]),
            "created_at": row["created_at"],
            "updated_at": row["updated_at"],
        }

    def create_session(
        self, *, scope: tuple[str, str], allowed_scopes: Iterable[tuple[str, str]],
        next_action: str, context_packet_id: str | None = None,
        checkpoint: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        _authorize(scope, allowed_scopes)
        if not isinstance(next_action, str) or not next_action.strip():
            raise SessionValidationError("next_action must be non-empty")
        if context_packet_id is not None and (not isinstance(context_packet_id, str) or not context_packet_id.strip()):
            raise SessionValidationError("context_packet_id must be non-empty when supplied")
        if checkpoint is not None and not isinstance(checkpoint, dict):
            raise SessionValidationError("checkpoint must be an object")
        now = _now()
        item = {
            "session_id": f"SES-{uuid4().hex}",
            "scope": {"kind": scope[0], "id": scope[1]},
            "state": "created",
            "version": 1,
            "context_packet_id": context_packet_id,
            "next_action": next_action.strip(),
            "checkpoint": checkpoint or {},
            "created_at": now,
            "updated_at": now,
        }
        with self._connect() as db:
            db.execute(
                """INSERT INTO task_sessions VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (item["session_id"], scope[0], scope[1], item["state"], item["version"],
                 context_packet_id, item["next_action"], json.dumps(item["checkpoint"], sort_keys=True),
                 now, now),
            )
        return item

    def get_session(self, session_id: str, *, allowed_scopes: Iterable[tuple[str, str]]) -> dict[str, Any]:
        with self._connect() as db:
            row = db.execute("SELECT * FROM task_sessions WHERE session_id = ?", (session_id,)).fetchone()
        if row is None:
            raise SessionNotFound(session_id)
        _authorize((row["scope_kind"], row["scope_id"]), allowed_scopes)
        return self._decode(row)

    def checkpoint(
        self, session_id: str, *, allowed_scopes: Iterable[tuple[str, str]],
        expected_version: int, state: str, next_action: str,
        context_packet_id: str | None = None, checkpoint: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        if state not in _STATES:
            raise SessionValidationError("unsupported session state")
        if not isinstance(next_action, str) or not next_action.strip():
            raise SessionValidationError("next_action must be non-empty")
        if checkpoint is not None and not isinstance(checkpoint, dict):
            raise SessionValidationError("checkpoint must be an object")
        with self._connect() as db:
            db.execute("BEGIN IMMEDIATE")
            row = db.execute("SELECT * FROM task_sessions WHERE session_id = ?", (session_id,)).fetchone()
            if row is None:
                raise SessionNotFound(session_id)
            scope = (row["scope_kind"], row["scope_id"])
            _authorize(scope, allowed_scopes)
            if row["version"] != expected_version:
                raise SessionConflict("stale session version")
            if state != row["state"] and state not in _TRANSITIONS[row["state"]]:
                raise SessionConflict(f"invalid transition: {row['state']} -> {state}")
            if context_packet_id is not None and (not isinstance(context_packet_id, str) or not context_packet_id.strip()):
                raise SessionValidationError("context_packet_id must be non-empty when supplied")
            updated = _now()
            version = expected_version + 1
            db.execute(
                """UPDATE task_sessions SET state=?, version=?, context_packet_id=?,
                   next_action=?, checkpoint_json=?, updated_at=?
                   WHERE session_id=? AND version=?""",
                (state, version, context_packet_id if context_packet_id is not None else row["context_packet_id"],
                 next_action.strip(),
                 json.dumps(checkpoint if checkpoint is not None else json.loads(row["checkpoint_json"]), sort_keys=True),
                 updated, session_id, expected_version),
            )
            if db.total_changes != 1:
                raise SessionConflict("session changed during checkpoint")
            result = db.execute("SELECT * FROM task_sessions WHERE session_id=?", (session_id,)).fetchone()
            return self._decode(result)
