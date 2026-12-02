"""Authenticated encryption and atomic backup/restore for SQLite snapshots."""
from __future__ import annotations

import hashlib
import os
import sqlite3
import tempfile
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Protocol
from uuid import uuid4

from cryptography.hazmat.primitives.ciphers.aead import AESGCM


_MAGIC = b"SAEQEBAK1"
_AAD = b"SAEQE:sqlite-backup:v1"


class BackupError(Exception):
    """Backup, authentication or restore operation failed."""


class BackupCipher(Protocol):
    def encrypt(self, plaintext: bytes, *, associated_data: bytes) -> bytes: ...
    def decrypt(self, ciphertext: bytes, *, associated_data: bytes) -> bytes: ...


class AESGCMBackupCipher:
    """AES-256-GCM envelope. Key management and rotation remain external."""

    def __init__(self, key: bytes):
        if not isinstance(key, bytes) or len(key) != 32:
            raise ValueError("AES-256-GCM requires exactly 32 key bytes")
        self._aead = AESGCM(key)

    def encrypt(self, plaintext: bytes, *, associated_data: bytes) -> bytes:
        nonce = os.urandom(12)
        return _MAGIC + nonce + self._aead.encrypt(nonce, plaintext, associated_data)

    def decrypt(self, ciphertext: bytes, *, associated_data: bytes) -> bytes:
        if not isinstance(ciphertext, bytes) or len(ciphertext) < len(_MAGIC) + 12 + 16:
            raise BackupError("backup envelope is truncated")
        if not ciphertext.startswith(_MAGIC):
            raise BackupError("unsupported backup envelope")
        nonce_start = len(_MAGIC)
        nonce = ciphertext[nonce_start:nonce_start + 12]
        payload = ciphertext[nonce_start + 12:]
        try:
            return self._aead.decrypt(nonce, payload, associated_data)
        except Exception as exc:
            raise BackupError("backup authentication failed") from exc


@dataclass(frozen=True)
class BackupArtifact:
    backup_id: str
    path: str
    created_at: str
    encrypted_sha256: str
    size_bytes: int


class SQLiteBackupManager:
    """Create authenticated encrypted snapshots and restore them atomically."""

    def __init__(self, database_path: str | Path, backup_directory: str | Path, cipher: BackupCipher):
        self.database_path = Path(database_path)
        self.backup_directory = Path(backup_directory)
        self.cipher = cipher

    def create_backup(self) -> BackupArtifact:
        if not self.database_path.is_file():
            raise BackupError("source database does not exist")
        self.backup_directory.mkdir(parents=True, exist_ok=True)
        backup_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "-" + uuid4().hex[:12]
        fd, snapshot_name = tempfile.mkstemp(prefix=".snapshot-", suffix=".sqlite3", dir=self.backup_directory)
        os.close(fd)
        snapshot = Path(snapshot_name)
        try:
            with sqlite3.connect(self.database_path) as source, sqlite3.connect(snapshot) as destination:
                source.backup(destination)
            plaintext = snapshot.read_bytes()
            encrypted = self.cipher.encrypt(plaintext, associated_data=_AAD)
            target = self.backup_directory / f"{backup_id}.sqlite3.aesgcm"
            flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
            fd = os.open(target, flags, 0o600)
            with os.fdopen(fd, "wb") as stream:
                stream.write(encrypted)
                stream.flush()
                os.fsync(stream.fileno())
            digest = hashlib.sha256(encrypted).hexdigest()
            return BackupArtifact(
                backup_id=backup_id, path=str(target), created_at=datetime.now(timezone.utc).isoformat(),
                encrypted_sha256=digest, size_bytes=len(encrypted),
            )
        except (sqlite3.Error, OSError) as exc:
            raise BackupError("could not create encrypted backup") from exc
        finally:
            snapshot.unlink(missing_ok=True)

    def verify_backup(self, backup_path: str | Path) -> dict[str, str | int]:
        path = self._owned_backup_path(backup_path)
        try:
            encrypted = path.read_bytes()
            plaintext = self.cipher.decrypt(encrypted, associated_data=_AAD)
            with tempfile.NamedTemporaryFile(suffix=".sqlite3") as temp:
                temp.write(plaintext)
                temp.flush()
                with sqlite3.connect(temp.name) as db:
                    result = db.execute("PRAGMA integrity_check").fetchone()[0]
                    if result != "ok":
                        raise BackupError("SQLite integrity check failed")
            return {"sha256": hashlib.sha256(encrypted).hexdigest(), "size_bytes": len(encrypted), "integrity": result}
        except OSError as exc:
            raise BackupError("could not read backup") from exc

    def restore_backup(self, backup_path: str | Path, target_path: str | Path, *, overwrite: bool = False) -> Path:
        source = self._owned_backup_path(backup_path)
        target = Path(target_path)
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists() and not overwrite:
            raise BackupError("restore target already exists")
        try:
            plaintext = self.cipher.decrypt(source.read_bytes(), associated_data=_AAD)
            fd, temp_name = tempfile.mkstemp(prefix=".restore-", suffix=".sqlite3", dir=target.parent)
            temp = Path(temp_name)
            try:
                with os.fdopen(fd, "wb") as stream:
                    stream.write(plaintext)
                    stream.flush()
                    os.fsync(stream.fileno())
                with sqlite3.connect(temp) as db:
                    result = db.execute("PRAGMA integrity_check").fetchone()[0]
                    if result != "ok":
                        raise BackupError("SQLite integrity check failed")
                if target.exists() and not overwrite:
                    raise BackupError("restore target already exists")
                os.chmod(temp, 0o600)
                os.replace(temp, target)
                return target
            finally:
                temp.unlink(missing_ok=True)
        except BackupError:
            raise
        except (OSError, sqlite3.Error) as exc:
            raise BackupError("restore failed") from exc

    def invalidate_all(self) -> list[str]:
        """Delete every encrypted snapshot in this configured directory."""
        self.backup_directory.mkdir(parents=True, exist_ok=True)
        removed: list[str] = []
        for path in self.backup_directory.glob("*.sqlite3.aesgcm"):
            if path.is_file() or path.is_symlink():
                path.unlink()
                removed.append(path.name)
        return removed

    def _owned_backup_path(self, backup_path: str | Path) -> Path:
        root = self.backup_directory.resolve()
        path = Path(backup_path).resolve()
        if path.parent != root or path.suffixes[-2:] != [".sqlite3", ".aesgcm"]:
            raise BackupError("backup path is outside the configured backup directory")
        if not path.is_file():
            raise BackupError("backup file does not exist")
        return path
