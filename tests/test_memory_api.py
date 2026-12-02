import base64
import hashlib
import hmac
import io
import json
import tempfile
import time
import unittest
from pathlib import Path

from saeqe_memory import MemoryService, MemoryStore
from saeqe_memory.auth import HMACBearerAuthenticator, VerifiedClaimsScopeAuthorizer
from saeqe_memory.http_api import MemoryAPI


SECRET = b"test-secret-material-that-is-at-least-32-bytes-long"


def b64(value):
    return base64.urlsafe_b64encode(value).rstrip(b"=").decode("ascii")


def token(*, subject="user-1", grants=None, secret=SECRET, issuer="https://core.test", audience="saeqe-memory", expiry=None, algorithm="HS256"):
    header = {"alg": algorithm, "typ": "JWT"}
    claims = {
        "iss": issuer, "aud": audience, "sub": subject,
        "exp": expiry if expiry is not None else time.time() + 300,
        "nbf": time.time() - 1,
        "scope_grants": grants if grants is not None else [{"kind": "project", "id": "P-1"}],
    }
    encoded = f"{b64(json.dumps(header).encode())}.{b64(json.dumps(claims).encode())}"
    signature = hmac.new(secret, encoded.encode("ascii"), hashlib.sha256).digest()
    return f"{encoded}.{b64(signature)}"


class MemoryAPITests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        store = MemoryStore(Path(self.temp.name) / "memory.sqlite3")
        store.initialize()
        self.service = MemoryService(store, VerifiedClaimsScopeAuthorizer())
        auth = HMACBearerAuthenticator(secret=SECRET, issuer="https://core.test", audience="saeqe-memory")
        self.app = MemoryAPI(self.service, auth, max_body_bytes=512)
        self.authorization = "Bearer " + token()

    def tearDown(self):
        self.temp.cleanup()

    def request(self, method, path, *, authorization=None, payload=None):
        raw = b"" if payload is None else json.dumps(payload).encode()
        environ = {
            "REQUEST_METHOD": method, "PATH_INFO": path, "QUERY_STRING": "",
            "HTTP_AUTHORIZATION": authorization or "", "CONTENT_LENGTH": str(len(raw)),
            "wsgi.input": io.BytesIO(raw),
        }
        captured = {}
        def start_response(status, headers):
            captured["status"] = status
            captured["headers"] = dict(headers)
        body = b"".join(self.app(environ, start_response))
        return captured, json.loads(body)

    def test_health_is_public_and_does_not_expose_data(self):
        response, payload = self.request("GET", "/healthz")
        self.assertEqual(response["status"], "200 OK")
        self.assertEqual(payload, {"status": "ok"})

    def test_missing_token_is_rejected(self):
        response, payload = self.request("GET", "/api/v1/memory/export")
        self.assertEqual(response["status"], "401 Unauthorized")
        self.assertEqual(payload["error"], "auth_required")

    def test_forged_signature_is_rejected(self):
        forged = token(secret=b"another-secret-material-that-is-at-least-32-bytes")
        response, _ = self.request("GET", "/api/v1/memory/export", authorization="Bearer " + forged)
        self.assertEqual(response["status"], "401 Unauthorized")

    def test_wrong_audience_is_rejected(self):
        wrong = token(audience="other-service")
        response, _ = self.request("GET", "/api/v1/memory/export", authorization="Bearer " + wrong)
        self.assertEqual(response["status"], "401 Unauthorized")

    def test_expired_token_is_rejected(self):
        expired = token(expiry=time.time() - 600)
        response, _ = self.request("GET", "/api/v1/memory/export", authorization="Bearer " + expired)
        self.assertEqual(response["status"], "401 Unauthorized")

    def test_create_and_read_record_uses_verified_exact_scope(self):
        now = "2026-12-02T00:00:00+00:00"
        record = {
            "record_id": "REC-API-1", "record_type": "fact",
            "scope": {"kind": "project", "id": "P-1"},
            "statement": "API integration test", "epistemic_status": "confirmed",
            "lifecycle_status": "active",
            "provenance": [{"source_type": "user_instruction", "source_id": "test", "observed_at": now}],
            "created_at": now, "updated_at": now,
        }
        created, _ = self.request("POST", "/api/v1/memory/records", authorization=self.authorization, payload=record)
        self.assertEqual(created["status"], "201 Created")
        read, payload = self.request("GET", "/api/v1/memory/records/REC-API-1", authorization=self.authorization)
        self.assertEqual(read["status"], "200 OK")
        self.assertEqual(payload["item"]["statement"], "API integration test")

    def test_cross_scope_record_is_denied(self):
        now = "2026-12-02T00:00:00+00:00"
        record = {
            "record_id": "REC-API-2", "record_type": "fact",
            "scope": {"kind": "project", "id": "P-2"},
            "statement": "must not write cross-scope", "epistemic_status": "confirmed",
            "lifecycle_status": "active",
            "provenance": [{"source_type": "user_instruction", "source_id": "test", "observed_at": now}],
            "created_at": now, "updated_at": now,
        }
        response, payload = self.request("POST", "/api/v1/memory/records", authorization=self.authorization, payload=record)
        self.assertEqual(response["status"], "403 Forbidden")
        self.assertEqual(payload["error"], "access_denied")

    def test_duplicate_grants_are_rejected_at_authentication(self):
        duplicate = token(grants=[{"kind": "project", "id": "P-1"}, {"kind": "project", "id": "P-1"}])
        response, _ = self.request("GET", "/api/v1/memory/export", authorization="Bearer " + duplicate)
        self.assertEqual(response["status"], "401 Unauthorized")

    def test_oversized_request_body_is_rejected(self):
        response, payload = self.request("POST", "/api/v1/memory/records", authorization=self.authorization, payload={"oversized": "x" * 2048})
        self.assertEqual(response["status"], "400 Bad Request")
        self.assertEqual(payload["error"], "invalid_request")


if __name__ == "__main__":
    unittest.main()
