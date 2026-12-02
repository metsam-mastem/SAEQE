import base64
import hashlib
import hmac
import io
import json
import time
import tempfile
import unittest
from pathlib import Path

from saeqe_memory import MemoryService, MemoryStore
from saeqe_memory.auth import HMACBearerAuthenticator, VerifiedClaimsScopeAuthorizer
from saeqe_memory.http_api import MemoryAPI
from saeqe_memory.nexus_runtime import NexusRuntime


SECRET = b"unified-api-test-secret-material-32-bytes-minimum"


def b64(value):
    return base64.urlsafe_b64encode(value).rstrip(b"=").decode("ascii")


def make_token(grants=None):
    header = {"alg": "HS256", "typ": "JWT"}
    claims = {
        "iss": "https://core.test", "aud": "saeqe-memory", "sub": "owner",
        "exp": time.time() + 300, "nbf": time.time() - 1,
        "scope_grants": grants or [{"kind": "project", "id": "P-1"}],
    }
    encoded = f"{b64(json.dumps(header).encode())}.{b64(json.dumps(claims).encode())}"
    signature = hmac.new(SECRET, encoded.encode("ascii"), hashlib.sha256).digest()
    return "Bearer " + encoded + "." + b64(signature)


class FakeModel:
    def complete(self, messages, *, max_tokens=1024, temperature=0.2):
        return "Plan: search authorized memory and summarize cited evidence."


class NexusAPIIntegrationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.db = Path(self.temp.name) / "saeqe.sqlite3"
        self.store = MemoryStore(self.db)
        self.store.initialize()
        authorizer = VerifiedClaimsScopeAuthorizer()
        self.service = MemoryService(self.store, authorizer)
        self.runtime = NexusRuntime(self.db, scope_authorizer=authorizer,
                                    memory_service=self.service, model_adapter=FakeModel())
        self.runtime.initialize()
        authenticator = HMACBearerAuthenticator(secret=SECRET, issuer="https://core.test", audience="saeqe-memory")
        self.app = MemoryAPI(self.service, authenticator, nexus_runtime=self.runtime)
        self.authorization = make_token()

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
        body = b"".join(self.app(environ, start_response))
        return captured, json.loads(body)

    def test_agent_and_mission_api_end_to_end(self):
        created, payload = self.request("POST", "/api/v1/agents", authorization=self.authorization,
            payload={"agent_id": "agent-api", "scope": {"kind": "project", "id": "P-1"},
                     "display_name": "API Agent", "persona": {"role": "researcher"}})
        self.assertEqual(created["status"], "201 Created")
        self.assertEqual(payload["agent"]["agent_id"], "agent-api")
        read, _ = self.request("GET", "/api/v1/agents/agent-api", authorization=self.authorization)
        self.assertEqual(read["status"], "200 OK")

        mission_created, mission_payload = self.request("POST", "/api/v1/missions", authorization=self.authorization,
            payload={"mission_id": "mission-api", "agent_id": "agent-api",
                     "scope": {"kind": "project", "id": "P-1"},
                     "objective": "Review project memory", "capabilities": ["memory.search"]})
        self.assertEqual(mission_created["status"], "201 Created")
        mission = mission_payload["mission"]
        self.assertEqual(mission["state"], "draft")

        for target in ("proposed", "authorized", "queued", "running"):
            response, data = self.request("POST", "/api/v1/missions/mission-api/transition",
                authorization=self.authorization,
                payload={"expected_version": mission["version"], "target_state": target})
            self.assertEqual(response["status"], "200 OK")
            mission = data["mission"]

        plan_response, plan_payload = self.request("POST", "/api/v1/missions/mission-api/plan",
            authorization=self.authorization, payload={})
        self.assertEqual(plan_response["status"], "200 OK")
        self.assertFalse(plan_payload["plan"]["execution_performed"])

        search_response, search_payload = self.request("POST", "/api/v1/missions/mission-api/capabilities/memory.search",
            authorization=self.authorization, payload={"query": "project context"})
        self.assertEqual(search_response["status"], "200 OK")
        self.assertEqual(search_payload["result"]["capability"], "memory.search")

        events_response, events_payload = self.request("GET", "/api/v1/missions/mission-api/events",
            authorization=self.authorization)
        self.assertEqual(events_response["status"], "200 OK")
        self.assertTrue(any(event["event_type"] == "mission.plan.drafted" for event in events_payload["events"]))

    def test_agent_scope_cannot_exceed_signed_grants(self):
        response, payload = self.request("POST", "/api/v1/agents", authorization=self.authorization,
            payload={"agent_id": "agent-denied", "scope": {"kind": "project", "id": "P-2"},
                     "display_name": "Denied", "persona": {}})
        self.assertEqual(response["status"], "403 Forbidden")
        self.assertEqual(payload["error"], "access_denied")

    def test_nexus_routes_require_authentication(self):
        response, payload = self.request("GET", "/api/v1/missions/unknown")
        self.assertEqual(response["status"], "401 Unauthorized")
        self.assertEqual(payload["error"], "auth_required")


if __name__ == "__main__":
    unittest.main()
