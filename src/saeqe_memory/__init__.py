"""Small, provider-neutral SQLite persistence slice for SAEQE Memory & Continuity.

Authorization is deliberately explicit: every read/write receives exact scope grants.
This module is a local service primitive, not an HTTP API or authentication system.
"""
from __future__ import annotations

import json
import sqlite3
from datetime import datetime
from pathlib import Path
from uuid import uuid4
from typing import Any, Iterable


class MemoryErrorBase(Exception):
    """Base error for the memory store."""


class AccessDenied(MemoryErrorBase):
    """The caller has no grant for the record's exact scope."""


class RecordNotFound(MemoryErrorBase):
    """No record exists for the requested identifier."""


class ValidationError(MemoryErrorBase):
    """A record violates the portable memory contract."""


_SCOPE_KINDS = {"global", "workspace", "project", "session", "knowledge"}
_RECORD_TYPES = {
    "preference", "principle", "definition", "requirement", "decision_reference",
    "fact", "hypothesis", "note", "task_context", "source_summary", "learning",
    "risk", "experiment",
}
_EPISTEMIC = {"confirmed", "proposed", "assumption", "unknown", "blocked", "superseded"}
_LIFECYCLE = {"active", "superseded", "archived", "tombstoned"}
_PROVENANCE_TYPES = {
    "user_instruction", "repository_file", "external_reference", "tool_result",
    "experiment", "system_event",
}


def _scope_key(scope: dict[str, str]) -> tuple[str, str]:
    return (scope["kind"], scope["id"])


def _parse_timestamp(value: Any, field: str) -> None:
    if not isinstance(value, str) or not value:
        raise ValidationError(f"{field} must be a non-empty ISO-8601 timestamp")
    try:
        datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValidationError(f"{field} must be an ISO-8601 timestamp") from exc


def validate_record(record: dict[str, Any]) -> None:
    if not isinstance(record, dict):
        raise ValidationError("record must be an object")
    required = {
        "record_id", "record_type", "scope", "statement", "epistemic_status",
        "lifecycle_status", "provenance", "created_at", "updated_at",
    }
    allowed = required | {
        "body", "confidence", "limitations", "valid_from", "valid_until",
        "supersedes", "superseded_by", "relations", "generated",
    }
    if required - record.keys():
        raise ValidationError(f"missing fields: {sorted(required - record.keys())}")
    if record.keys() - allowed:
        raise ValidationError(f"unexpected fields: {sorted(record.keys() - allowed)}")
    if not isinstance(record["record_id"], str) or not record["record_id"].strip():
        raise ValidationError("record_id must be a non-empty string")
    if not isinstance(record["record_type"], str) or record["record_type"] not in _RECORD_TYPES:
        raise ValidationError("unsupported record_type")
    scope = record["scope"]
    if not isinstance(scope, dict) or set(scope) != {"kind", "id"}:
        raise ValidationError("scope must contain exactly kind and id")
    if not isinstance(scope["kind"], str) or scope["kind"] not in _SCOPE_KINDS or not isinstance(scope["id"], str) or not scope["id"]:
        raise ValidationError("invalid scope")
    if not isinstance(record["statement"], str) or not record["statement"].strip():
        raise ValidationError("statement must be non-empty")
    if not isinstance(record["epistemic_status"], str) or record["epistemic_status"] not in _EPISTEMIC:
        raise ValidationError("invalid epistemic_status")
    if not isinstance(record["lifecycle_status"], str) or record["lifecycle_status"] not in _LIFECYCLE:
        raise ValidationError("invalid lifecycle_status")
    if not isinstance(record["provenance"], list) or not record["provenance"]:
        raise ValidationError("at least one provenance item is required")
    for source in record["provenance"]:
        if not isinstance(source, dict) or not {"source_type", "source_id", "observed_at"} <= source.keys():
            raise ValidationError("provenance requires source_type, source_id and observed_at")
        if not isinstance(source["source_type"], str) or source["source_type"] not in _PROVENANCE_TYPES or not isinstance(source["source_id"], str) or not source["source_id"]:
            raise ValidationError("invalid provenance source")
        _parse_timestamp(source["observed_at"], "provenance.observed_at")
    for field in ("created_at", "updated_at"):
        _parse_timestamp(record[field], field)
    for field in ("valid_from", "valid_until"):
        if field in record:
            _parse_timestamp(record[field], field)
    if "confidence" in record and (
        not isinstance(record["confidence"], (int, float)) or not 0 <= record["confidence"] <= 1
    ):
        raise ValidationError("confidence must be between 0 and 1")
    if "limitations" in record and not isinstance(record["limitations"], list):
        raise ValidationError("limitations must be an array")
    if "relations" in record and not isinstance(record["relations"], list):
        raise ValidationError("relations must be an array")
    if "generated" in record:
        generated = record["generated"]
        if not isinstance(generated, dict) or not isinstance(generated.get("is_generated"), bool):
            raise ValidationError("generated.is_generated must be boolean")


class MemoryStore:
    """SQLite-backed record store with exact-scope authorization checks."""

    def __init__(self, database_path: str | Path):
        self.database_path = str(database_path)

    def _connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.database_path)
        connection.row_factory = sqlite3.Row
        return connection

    def initialize(self) -> None:
        Path(self.database_path).parent.mkdir(parents=True, exist_ok=True)
        with self._connect() as db:
            db.executescript("""
                PRAGMA foreign_keys = ON;
                CREATE TABLE IF NOT EXISTS memory_records (
                    record_id TEXT PRIMARY KEY,
                    scope_kind TEXT NOT NULL,
                    scope_id TEXT NOT NULL,
                    statement TEXT NOT NULL,
                    lifecycle_status TEXT NOT NULL,
                    payload_json TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                );
                CREATE INDEX IF NOT EXISTS idx_memory_scope
                    ON memory_records(scope_kind, scope_id, lifecycle_status);
                CREATE TABLE IF NOT EXISTS memory_audit (
                    event_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    record_id TEXT NOT NULL,
                    scope_kind TEXT NOT NULL,
                    scope_id TEXT NOT NULL,
                    actor_id TEXT NOT NULL,
                    action TEXT NOT NULL,
                    occurred_at TEXT NOT NULL
                );
            """)

    @staticmethod
    def _authorize(scope: tuple[str, str], allowed_scopes: Iterable[tuple[str, str]]) -> None:
        if scope not in set(allowed_scopes):
            raise AccessDenied(f"no grant for scope {scope[0]}:{scope[1]}")

    @staticmethod
    def _audit(db: sqlite3.Connection, record: dict[str, Any], action: str, actor_id: str) -> None:
        scope = record["scope"]
        db.execute(
            "INSERT INTO memory_audit(record_id, scope_kind, scope_id, actor_id, action, occurred_at) VALUES (?, ?, ?, ?, ?, ?)",
            (record["record_id"], scope["kind"], scope["id"], actor_id, action, datetime.now().astimezone().isoformat()),
        )

    def put(self, record: dict[str, Any], *, allowed_scopes: Iterable[tuple[str, str]], actor_id: str = "local-user") -> None:
        validate_record(record)
        scope = _scope_key(record["scope"])
        self._authorize(scope, allowed_scopes)
        payload = json.dumps(record, ensure_ascii=False, sort_keys=True)
        with self._connect() as db:
            existing = db.execute("SELECT scope_kind, scope_id FROM memory_records WHERE record_id = ?", (record["record_id"],)).fetchone()
            if existing and (existing["scope_kind"], existing["scope_id"]) != scope:
                raise AccessDenied("record scope is immutable; create a new record and supersede the old one")
            action = "update" if existing else "create"
            db.execute("""
                INSERT INTO memory_records(record_id, scope_kind, scope_id, statement, lifecycle_status, payload_json, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(record_id) DO UPDATE SET
                    statement=excluded.statement,
                    lifecycle_status=excluded.lifecycle_status,
                    payload_json=excluded.payload_json,
                    updated_at=excluded.updated_at
            """, (record["record_id"], scope[0], scope[1], record["statement"], record["lifecycle_status"], payload, record["created_at"], record["updated_at"]))
            self._audit(db, record, action, actor_id)

    def get(self, record_id: str, *, allowed_scopes: Iterable[tuple[str, str]]) -> dict[str, Any]:
        with self._connect() as db:
            row = db.execute("SELECT * FROM memory_records WHERE record_id = ?", (record_id,)).fetchone()
        if row is None:
            raise RecordNotFound(record_id)
        self._authorize((row["scope_kind"], row["scope_id"]), allowed_scopes)
        return json.loads(row["payload_json"])

    def search(self, query: str, *, allowed_scopes: Iterable[tuple[str, str]], limit: int = 20) -> list[dict[str, Any]]:
        grants = sorted(set(allowed_scopes))
        if not grants or not query.strip():
            return []
        clauses = " OR ".join("(scope_kind = ? AND scope_id = ?)" for _ in grants)
        params: list[Any] = [value for pair in grants for value in pair]
        params.extend([f"%{query.strip()}%", max(1, min(int(limit), 100))])
        with self._connect() as db:
            rows = db.execute(
                f"SELECT payload_json FROM memory_records WHERE ({clauses}) AND lifecycle_status = 'active' AND statement LIKE ? ORDER BY updated_at DESC LIMIT ?",
                params,
            ).fetchall()
        return [json.loads(row["payload_json"]) for row in rows]

    def delete(self, record_id: str, *, allowed_scopes: Iterable[tuple[str, str]], actor_id: str = "local-user") -> None:
        with self._connect() as db:
            row = db.execute("SELECT * FROM memory_records WHERE record_id = ?", (record_id,)).fetchone()
            if row is None:
                raise RecordNotFound(record_id)
            scope = (row["scope_kind"], row["scope_id"])
            self._authorize(scope, allowed_scopes)
            db.execute(
                "INSERT INTO memory_audit(record_id, scope_kind, scope_id, actor_id, action, occurred_at) VALUES (?, ?, ?, ?, ?, ?)",
                (record_id, scope[0], scope[1], actor_id, "delete", datetime.now().astimezone().isoformat()),
            )
            db.execute("DELETE FROM memory_records WHERE record_id = ?", (record_id,))

    def export_records(self, *, allowed_scopes: Iterable[tuple[str, str]]) -> list[dict[str, Any]]:
        grants = sorted(set(allowed_scopes))
        if not grants:
            return []
        clauses = " OR ".join("(scope_kind = ? AND scope_id = ?)" for _ in grants)
        params = [value for pair in grants for value in pair]
        with self._connect() as db:
            rows = db.execute(
                f"SELECT payload_json FROM memory_records WHERE {clauses} ORDER BY scope_kind, scope_id, record_id",
                params,
            ).fetchall()
        return [json.loads(row["payload_json"]) for row in rows]


    def build_context_packet(
        self,
        *,
        allowed_scopes: Iterable[tuple[str, str]],
        next_action: str,
        limit: int = 50,
    ) -> dict[str, Any]:
        """Assemble a portable handoff from active records in granted scopes only."""
        if not isinstance(next_action, str) or not next_action.strip():
            raise ValidationError("next_action must be non-empty")
        grants = set(allowed_scopes)
        items = self.export_records(allowed_scopes=grants)
        active = [item for item in items if item.get("lifecycle_status") == "active"]
        active.sort(key=lambda item: (item.get("updated_at", ""), item["record_id"]), reverse=True)
        selected = active[:max(1, min(int(limit), 100))]
        return {
            "packet_id": f"CTX-{uuid4().hex}",
            "packet_version": 1,
            "generated_at": datetime.now().astimezone().isoformat(),
            "scope_grants": [{"kind": kind, "id": scope_id} for kind, scope_id in sorted(grants)],
            "record_ids": [item["record_id"] for item in selected],
            "records": selected,
            "next_action": next_action.strip(),
        }

    def audit_events(self) -> list[dict[str, Any]]:
        """Internal diagnostics only; never expose this method as an unauthenticated API."""
        with self._connect() as db:
            rows = db.execute("SELECT record_id, scope_kind, scope_id, actor_id, action, occurred_at FROM memory_audit ORDER BY event_id").fetchall()
        return [dict(row) for row in rows]
