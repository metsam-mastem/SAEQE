import json
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer

from saeqe_memory.model_adapter import ModelProviderError, OpenAICompatibleChatAdapter


class Handler(BaseHTTPRequestHandler):
    received = None
    response_payload = {"choices": [{"message": {"content": "Plan: inspect authorized project notes."}}]}
    def do_POST(self):
        length = int(self.headers.get("Content-Length", "0"))
        Handler.received = {
            "path": self.path, "auth": self.headers.get("Authorization"),
            "body": json.loads(self.rfile.read(length)),
        }
        body = json.dumps(Handler.response_payload).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def log_message(self, *_):
        pass


class ModelAdapterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(("127.0.0.1", 0), Handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base_url = f"http://127.0.0.1:{cls.server.server_port}/v1"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.thread.join(timeout=2)
        cls.server.server_close()

    def test_openai_compatible_request_and_response(self):
        adapter = OpenAICompatibleChatAdapter(base_url=self.base_url, model="local-model", api_key="test-key")
        result = adapter.complete([{"role": "user", "content": "Plan this task"}], max_tokens=200)
        self.assertIn("inspect authorized", result)
        self.assertEqual(Handler.received["path"], "/v1/chat/completions")
        self.assertEqual(Handler.received["auth"], "Bearer test-key")
        self.assertEqual(Handler.received["body"]["model"], "local-model")
        self.assertFalse(Handler.received["body"]["stream"])

    def test_rejects_embedded_url_credentials_and_bad_messages(self):
        with self.assertRaises(ValueError):
            OpenAICompatibleChatAdapter(base_url="http://user:pass@localhost/v1", model="m")
        adapter = OpenAICompatibleChatAdapter(base_url=self.base_url, model="m")
        with self.assertRaises(ValueError):
            adapter.complete([{"role": "tool", "content": "x"}])

    def test_provider_response_size_is_bounded(self):
        adapter = OpenAICompatibleChatAdapter(base_url=self.base_url, model="m", max_response_bytes=8)
        with self.assertRaises(ModelProviderError):
            adapter.complete([{"role": "user", "content": "hello"}])


if __name__ == "__main__":
    unittest.main()
