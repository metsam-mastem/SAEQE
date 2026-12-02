"""Provider-neutral OpenAI-compatible chat-completion adapter."""
from __future__ import annotations

import json
from typing import Any, Protocol
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen


class ModelProviderError(Exception):
    """Provider call failed or returned an invalid response."""


class ModelAdapter(Protocol):
    def complete(self, messages: list[dict[str, str]], *, max_tokens: int = 1024,
                 temperature: float = 0.2) -> str: ...


class OpenAICompatibleChatAdapter:
    """Adapter for self-hosted or hosted OpenAI-compatible chat endpoints."""

    def __init__(self, *, base_url: str, model: str, api_key: str | None = None,
                 timeout_seconds: float = 30.0, max_response_bytes: int = 2_000_000):
        parsed = urlparse(base_url)
        if parsed.scheme not in {"http", "https"} or not parsed.netloc or parsed.username or parsed.password:
            raise ValueError("base_url must be an absolute HTTP(S) URL without embedded credentials")
        if not isinstance(model, str) or not model.strip():
            raise ValueError("model is required")
        if timeout_seconds <= 0 or timeout_seconds > 180:
            raise ValueError("timeout must be between 0 and 180 seconds")
        self.endpoint = base_url.rstrip("/")
        if not self.endpoint.endswith("/chat/completions"):
            self.endpoint += "/chat/completions"
        self.model = model.strip()
        self.api_key = api_key
        self.timeout_seconds = timeout_seconds
        self.max_response_bytes = max_response_bytes

    def complete(self, messages: list[dict[str, str]], *, max_tokens: int = 1024,
                 temperature: float = 0.2) -> str:
        if not isinstance(messages, list) or not messages:
            raise ValueError("messages must be a non-empty array")
        if any(not isinstance(item, dict) or set(item) != {"role", "content"}
               or item["role"] not in {"system", "user", "assistant"}
               or not isinstance(item["content"], str) for item in messages):
            raise ValueError("messages must contain only role/content text objects")
        if isinstance(max_tokens, bool) or not isinstance(max_tokens, int) or not 1 <= max_tokens <= 8192:
            raise ValueError("max_tokens must be between 1 and 8192")
        if isinstance(temperature, bool) or not isinstance(temperature, (int, float)) or not 0 <= temperature <= 2:
            raise ValueError("temperature must be between 0 and 2")
        payload = json.dumps({
            "model": self.model, "messages": messages,
            "max_tokens": max_tokens, "temperature": temperature, "stream": False,
        }).encode("utf-8")
        headers = {"Content-Type": "application/json", "Accept": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        request = Request(self.endpoint, data=payload, headers=headers, method="POST")
        try:
            with urlopen(request, timeout=self.timeout_seconds) as response:
                raw = response.read(self.max_response_bytes + 1)
            if len(raw) > self.max_response_bytes:
                raise ModelProviderError("provider response exceeds configured size limit")
            result: Any = json.loads(raw.decode("utf-8"))
        except HTTPError as exc:
            raise ModelProviderError(f"provider returned HTTP {exc.code}") from exc
        except (URLError, TimeoutError, OSError) as exc:
            raise ModelProviderError("provider request failed") from exc
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise ModelProviderError("provider returned invalid JSON") from exc
        try:
            content = result["choices"][0]["message"]["content"]
        except (KeyError, IndexError, TypeError) as exc:
            raise ModelProviderError("provider response is missing choices[0].message.content") from exc
        if not isinstance(content, str):
            raise ModelProviderError("provider content must be text")
        return content
