"""Explicit, scope-aware retention planning and guarded purge execution."""
from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import Any, Callable

from . import MemoryPrincipal, MemoryService


class RetentionError(Exception):
    """Retention policy or execution is unsafe or invalid."""


class RetentionManager:
    """Preview expiry and purge only after all configured backups are invalidated."""

    def __init__(self, service: MemoryService, *, retention_seconds_by_type: dict[str, int],
                 backup_invalidator: Callable[[], Any] | None = None,
                 clock: Callable[[], datetime] = lambda: datetime.now(timezone.utc)):
        if not isinstance(retention_seconds_by_type, dict) or not retention_seconds_by_type:
            raise ValueError("explicit retention rules are required")
        rules: dict[str, int] = {}
        for record_type, seconds in retention_seconds_by_type.items():
            if not isinstance(record_type, str) or not record_type.strip():
                raise ValueError("record type must be non-empty")
            if isinstance(seconds, bool) or not isinstance(seconds, int) or seconds <= 0:
                raise ValueError("retention periods must be positive integer seconds")
            rules[record_type] = seconds
        self.service, self.rules = service, rules
        self.backup_invalidator, self.clock = backup_invalidator, clock

    @staticmethod
    def _timestamp(value: str) -> datetime:
        try:
            parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
        except (AttributeError, ValueError) as exc:
            raise RetentionError("record timestamp is invalid") from exc
        if parsed.tzinfo is None:
            raise RetentionError("record timestamp must include a timezone")
        return parsed.astimezone(timezone.utc)

    def preview(self, principal: MemoryPrincipal) -> dict[str, Any]:
        now = self.clock()
        if now.tzinfo is None:
            raise RetentionError("retention clock must be timezone-aware")
        now = now.astimezone(timezone.utc)
        eligible: list[dict[str, str]] = []
        skipped: list[dict[str, str]] = []
        for record in self.service.export(principal):
            record_type = record.get("record_type")
            period = self.rules.get(record_type)
            if period is None:
                skipped.append({"record_id": record.get("record_id", ""), "reason": "no_retention_rule"})
                continue
            try:
                created = self._timestamp(record["created_at"])
                expires = self._timestamp(record["valid_until"]) if record.get("valid_until") else created + timedelta(seconds=period)
                updated = self._timestamp(record["updated_at"])
            except (KeyError, RetentionError):
                skipped.append({"record_id": record.get("record_id", ""), "reason": "invalid_or_timezone_missing_timestamp"})
                continue
            if expires <= now:
                eligible.append({"record_id": record["record_id"], "record_type": record_type,
                                 "expected_updated_at": updated.isoformat(), "expires_at": expires.isoformat()})
        return {"evaluated_at": now.isoformat(), "eligible": eligible, "skipped": skipped,
                "eligible_count": len(eligible), "skipped_count": len(skipped)}

    def purge(self, principal: MemoryPrincipal, *, execute: bool = False) -> dict[str, Any]:
        plan = self.preview(principal)
        if not execute or not plan["eligible"]:
            return {"dry_run": True, **plan, "deleted": [], "changed_or_missing": []}
        if self.backup_invalidator is None:
            raise RetentionError("backup invalidation is required before destructive retention")
        self.backup_invalidator()
        deleted: list[str] = []
        changed: list[str] = []
        for candidate in plan["eligible"]:
            removed = self.service.delete_if_unchanged(
                principal, candidate["record_id"], expected_updated_at=candidate["expected_updated_at"])
            (deleted if removed else changed).append(candidate["record_id"])
        return {"dry_run": False, **plan, "deleted": deleted, "changed_or_missing": changed}
