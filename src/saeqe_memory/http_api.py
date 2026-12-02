"""Dependency-free WSGI HTTP adapter for SAEQE MemoryService.

Place behind a TLS-terminating reverse proxy. Authentication is delegated to a
trusted Core issuer via signed bearer tokens; this adapter never issues tokens.
"""
from __future__ import annotations

import json
from typing import Any, Callable
from urllib.parse import parse_qs, unquote

from . import AccessDenied, MemoryService, RecordNotFound, ValidationError
from .auth import AuthenticationError, HMACBearerAuthenticator


class MemoryAPI:
    def __init__(
        self, service: MemoryService, authenticator: HMACBearerAuthenticator,
        *, max_body_bytes: int = 1_048_576,
    ):
        if max_body_bytes < 1 or max_body_bytes > 10_485_760:
            raise ValueError("max_body_bytes must be between 1 and 10485760")
        self.service = service
        self.authenticator = authenticator
        self.max_body_bytes = max_body_bytes

    def __call__(self, environ: dict[str, Any], start_response: Callable[..., Any]):
        method = environ.get("REQUEST_METHOD", "GET").upper()
        path = environ.get("PATH_INFO", "/")
        if method == "GET" and path == "/healthz":
            return self._respond(start_response, "200 OK", {"status": "ok"})
        try:
            principal = self.authenticator.authenticate(environ.get("HTTP_AUTHORIZATION"))
            query = parse_qs(environ.get("QUERY_STRING", ""), keep_blank_values=True)
            if method == "GET" and path == "/api/v1/memory/search":
                term = query.get("q", [""])[0]
                if not term.strip():
                    return self._respond(start_response, "400 Bad Request", {"error": "query_required"})
                return self._respond(start_response, "200 OK", {"items": self.service.search(principal, term)})
            if method == "GET" and path == "/api/v1/memory/export":
                return self._respond(start_response, "200 OK", {"items": self.service.export(principal)})
            if method == "POST" and path == "/api/v1/memory/records":
                record = self._read_json(environ)
                self.service.put_record(principal, record)
                return self._respond(start_response, "201 Created", {"record_id": record.get("record_id")})
            if path.startswith("/api/v1/memory/records/"):
                record_id = unquote(path.rsplit("/", 1)[-1])
                if not record_id:
                    return self._respond(start_response, "404 Not Found", {"error": "not_found"})
                if method == "GET":
                    return self._respond(start_response, "200 OK", {"item": self.service.get_record(principal, record_id)})
                if method == "DELETE":
                    self.service.delete_record(principal, record_id)
                    return self._respond(start_response, "200 OK", {"deleted": True, "record_id": record_id})
            if method == "POST" and path == "/api/v1/context-packets":
                payload = self._read_json(environ)
                next_action = payload.get("next_action")
                if not isinstance(next_action, str) or not next_action.strip():
                    return self._respond(start_response, "400 Bad Request", {"error": "next_action_required"})
                packet = self.service.create_context_packet(principal, next_action=next_action)
                return self._respond(start_response, "201 Created", {"packet": packet})
            if method == "GET" and path.startswith("/api/v1/context-packets/"):
                packet_id = unquote(path.rsplit("/", 1)[-1])
                return self._respond(start_response, "200 OK", {"packet": self.service.get_context_packet(principal, packet_id)})
            return self._respond(start_response, "404 Not Found", {"error": "not_found"})
        except AuthenticationError:
            return self._respond(start_response, "401 Unauthorized", {"error": "auth_required"})
        except AccessDenied:
            return self._respond(start_response, "403 Forbidden", {"error": "access_denied"})
        except RecordNotFound:
            return self._respond(start_response, "404 Not Found", {"error": "not_found"})
        except ValidationError:
            return self._respond(start_response, "400 Bad Request", {"error": "validation_error"})
        except (json.JSONDecodeError, UnicodeDecodeError, ValueError):
            return self._respond(start_response, "400 Bad Request", {"error": "invalid_request"})
        except OverflowError:
            return self._respond(start_response, "400 Bad Request", {"error": "invalid_request"})

    def _read_json(self, environ: dict[str, Any]) -> dict[str, Any]:
        raw_length = environ.get("CONTENT_LENGTH", "")
        try:
            length = int(raw_length)
        except (TypeError, ValueError) as exc:
            raise ValueError("content length required") from exc
        if length < 1 or length > self.max_body_bytes:
            raise ValueError("invalid request body size")
        stream = environ.get("wsgi.input")
        raw = stream.read(length)
        if len(raw) != length:
            raise ValueError("truncated request body")
        payload = json.loads(raw.decode("utf-8"))
        if not isinstance(payload, dict):
            raise ValueError("request body must be an object")
        return payload

    @staticmethod
    def _respond(start_response: Callable[..., Any], status: str, payload: dict[str, Any]):
        body = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        start_response(status, [
            ("Content-Type", "application/json; charset=utf-8"),
            ("Content-Length", str(len(body))),
            ("Cache-Control", "no-store"),
            ("X-Content-Type-Options", "nosniff"),
        ])
        return [body]


def create_app(service: MemoryService, authenticator: HMACBearerAuthenticator) -> MemoryAPI:
    return MemoryAPI(service, authenticator)
