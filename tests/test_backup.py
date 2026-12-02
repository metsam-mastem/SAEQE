import sqlite3
import tempfile
import unittest
from pathlib import Path

from saeqe_memory.backup import AESGCMBackupCipher, BackupError, SQLiteBackupManager


KEY = b"0123456789abcdef0123456789abcdef"


class EncryptedBackupTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.database = self.root / "source.sqlite3"
        with sqlite3.connect(self.database) as db:
            db.execute("CREATE TABLE sample (id INTEGER PRIMARY KEY, value TEXT NOT NULL)")
            db.execute("INSERT INTO sample(value) VALUES ('before-backup')")
        self.backups = self.root / "backups"
        self.manager = SQLiteBackupManager(self.database, self.backups, AESGCMBackupCipher(KEY))

    def tearDown(self):
        self.temp.cleanup()

    def test_backup_is_encrypted_and_restores_consistent_snapshot(self):
        artifact = self.manager.create_backup()
        self.assertTrue(Path(artifact.path).read_bytes().startswith(b"SAEQEBAK1"))
        self.assertEqual(self.manager.verify_backup(artifact.path)["integrity"], "ok")
        with sqlite3.connect(self.database) as db:
            db.execute("UPDATE sample SET value='after-backup'")
        restored = self.root / "restored.sqlite3"
        self.manager.restore_backup(artifact.path, restored)
        with sqlite3.connect(restored) as db:
            value = db.execute("SELECT value FROM sample").fetchone()[0]
        self.assertEqual(value, "before-backup")

    def test_wrong_key_cannot_verify_or_restore(self):
        artifact = self.manager.create_backup()
        wrong = SQLiteBackupManager(self.database, self.backups, AESGCMBackupCipher(b"x" * 32))
        with self.assertRaises(BackupError):
            wrong.verify_backup(artifact.path)
        with self.assertRaises(BackupError):
            wrong.restore_backup(artifact.path, self.root / "bad.sqlite3")

    def test_tampering_is_detected(self):
        artifact = self.manager.create_backup()
        path = Path(artifact.path)
        content = bytearray(path.read_bytes())
        content[-1] ^= 0x01
        path.write_bytes(content)
        with self.assertRaises(BackupError):
            self.manager.verify_backup(path)

    def test_restore_refuses_to_overwrite_by_default(self):
        artifact = self.manager.create_backup()
        target = self.root / "existing.sqlite3"
        target.write_text("keep")
        with self.assertRaises(BackupError):
            self.manager.restore_backup(artifact.path, target)
        self.assertEqual(target.read_text(), "keep")

    def test_backup_path_must_be_inside_configured_directory(self):
        outside = self.root / "outside.sqlite3.aesgcm"
        outside.write_bytes(b"not-a-backup")
        with self.assertRaises(BackupError):
            self.manager.verify_backup(outside)

    def test_invalidate_all_removes_local_encrypted_snapshots(self):
        first = self.manager.create_backup()
        second = self.manager.create_backup()
        removed = self.manager.invalidate_all()
        self.assertEqual(set(removed), {Path(first.path).name, Path(second.path).name})
        self.assertEqual(list(self.backups.glob("*.sqlite3.aesgcm")), [])

    def test_backup_artifact_has_checksum_and_restrictive_permissions(self):
        artifact = self.manager.create_backup()
        self.assertEqual(len(artifact.encrypted_sha256), 64)
        self.assertEqual(Path(artifact.path).stat().st_mode & 0o777, 0o600)


if __name__ == "__main__":
    unittest.main()
