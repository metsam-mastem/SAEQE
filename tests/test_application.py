import io
import tempfile
import unittest
from pathlib import Path

from saeqe_memory.application import build_application


class ApplicationFactoryTests(unittest.TestCase):
    def test_builds_memory_and_nexus_app_from_host_config(self):
        with tempfile.TemporaryDirectory() as temp:
            app = build_application({
                "SAEQE_DB_PATH": str(Path(temp) / "runtime.sqlite3"),
                "SAEQE_CORE_ISSUER": "https://core.test",
                "SAEQE_MEMORY_AUDIENCE": "saeqe-memory",
                "SAEQE_CORE_HS256_SECRET": "0123456789abcdef0123456789abcdef",
            })
            environ = {
                "REQUEST_METHOD": "GET", "PATH_INFO": "/healthz", "QUERY_STRING": "",
                "CONTENT_LENGTH": "0", "wsgi.input": io.BytesIO(b""),
            }
            captured = {}
            def start_response(status, headers):
                captured["status"] = status
            body = b"".join(app(environ, start_response))
            self.assertEqual(captured["status"], "200 OK")
            self.assertEqual(body, b'{"status":"ok"}')

    def test_requires_trusted_issuer_and_minimum_secret(self):
        with self.assertRaises(ValueError):
            build_application({"SAEQE_CORE_HS256_SECRET": "short"})
        with self.assertRaises(ValueError):
            build_application({
                "SAEQE_CORE_ISSUER": "https://core.test",
                "SAEQE_CORE_HS256_SECRET": "0123456789abcdef0123456789abcdef",
            })

    def test_model_configuration_must_be_complete(self):
        with tempfile.TemporaryDirectory() as temp:
            with self.assertRaises(ValueError):
                build_application({
                    "SAEQE_DB_PATH": str(Path(temp) / "runtime.sqlite3"),
                    "SAEQE_CORE_ISSUER": "https://core.test",
                    "SAEQE_CORE_HS256_SECRET": "0123456789abcdef0123456789abcdef",
                    "SAEQE_MODEL_BASE_URL": "http://127.0.0.1:11434/v1",
                })


if __name__ == "__main__":
    unittest.main()
