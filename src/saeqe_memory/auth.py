"""HS256 bearer-token verification for trusted Core-issued Memory API access.

Tokens must be issued by a trusted identity/Core service. This module verifies
claims; it does not issue tokens or provide a user-login endpoint.
"""
from __future__ import annotations

import base64
import hashlib
import hmac
import json
import time
from dataclasses import dataclass
from typing import Any

from . import AccessDenied, MemoryPrincipal


class AuthenticationError(Exception):
    """Bearer token is absent, invalid, expired or intended for another service."""


@dataclass(frozen=True)
class VerifiedMemoryPrincipal(MemoryPrincipal):
    """Memory principal created only after cryptographic token verification."""
    scope_grants: tuple[tuple[str, str], ...]


class VerifiedClaimsScopeAuthorizer:
    """Expose only exact scope grants carried in a verified Core-signed token."""

    def scopes_for(self, principal: MemoryPrincipal) -> tuple[tuple[str, str], ...]:
        if not isinstance(principal, VerifiedMemoryPrincipal):
            raise AccessDenied("verified Core principal required")
        return principal.scope_grants


def _b64url_decode(value: str) -> bytes:
    if not isinstance(value, str) or not value:
        raise AuthenticationError("malformed token segment")
    try:
        return base64.urlsafe_b64decode(value + "=" * (-len(value) % 4))
    except Exception as exc:
        raise AuthenticationError("malformed token encoding") from exc


class HMACBearerAuthenticator:
    """Verify compact JWTs signed by a trusted Core issuer using HS256."""

    def __init__(
        self, *, secret: bytes, issuer: str, audience: str,
        clock_skew_seconds: int = 30, clock: Any = time.time,
    ):
        if not isinstance(secret, bytes) or len(secret) < 32:
            raise ValueError("HS256 secret must contain at least 32 bytes")
        if not issuer or not audience:
            raise ValueError("issuer and audience are required")
        if clock_skew_seconds < 0 or clock_skew_seconds > 300:
            raise ValueError("clock skew must be between 0 and 300 seconds")
        self._secret = secret
        self.issuer = issuer
        self.audience = audience
        self.clock_skew_seconds = clock_skew_seconds
        self._clock = clock

    def authenticate(self, authorization: str | None) -> VerifiedMemoryPrincipal:
        if not isinstance(authorization, str) or not authorization.startswith("Bearer "):
            raise AuthenticationError("bearer token required")
        token = authorization[7:].strip()
        if not token or len(token) > 16384:
            raise AuthenticationError("invalid bearer token size")
        parts = token.split(".")
        if len(parts) != 3:
            raise AuthenticationError("malformed bearer token")
        header_raw, claims_raw, signature_raw = parts
        header = self._decode_object(header_raw)
        claims = self._decode_object(claims_raw)
        if header.get("alg") != "HS256" or header.get("typ", "JWT") != "JWT":
            raise AuthenticationError("unsupported token algorithm or type")
        signing_input = f"{header_raw}.{claims_raw}".encode("ascii")
        expected = hmac.new(self._secret, signing_input, hashlib.sha256).digest()
        supplied = _b64url_decode(signature_raw)
        if not hmac.compare_digest(expected, supplied):
            raise AuthenticationError("invalid token signature")
        now = self._clock()
        if claims.get("iss") != self.issuer:
            raise AuthenticationError("invalid token issuer")
        audience = claims.get("aud")
        if not (audience == self.audience or isinstance(audience, list) and self.audience in audience):
            raise AuthenticationError("invalid token audience")
        subject = claims.get("sub")
        if not isinstance(subject, str) or not subject.strip():
            raise AuthenticationError("token subject is required")
        exp = claims.get("exp")
        nbf = claims.get("nbf", 0)
        if isinstance(exp, bool) or not isinstance(exp, (int, float)):
            raise AuthenticationError("token expiry is required")
        if isinstance(nbf, bool) or not isinstance(nbf, (int, float)):
            raise AuthenticationError("invalid token not-before claim")
        if now > exp + self.clock_skew_seconds:
            raise AuthenticationError("token expired")
        if now + self.clock_skew_seconds < nbf:
            raise AuthenticationError("token not yet valid")
        raw_grants = claims.get("scope_grants")
        if not isinstance(raw_grants, list) or not raw_grants:
            raise AuthenticationError("exact scope grants are required")
        grants: set[tuple[str, str]] = set()
        allowed_kinds = {"global", "workspace", "project", "session", "knowledge"}
        for item in raw_grants:
            if not isinstance(item, dict) or set(item) != {"kind", "id"}:
                raise AuthenticationError("invalid scope grant")
            kind, identifier = item["kind"], item["id"]
            if kind not in allowed_kinds or not isinstance(identifier, str) or not identifier.strip():
                raise AuthenticationError("invalid scope grant")
            grants.add((kind, identifier))
        if len(grants) != len(raw_grants):
            raise AuthenticationError("duplicate scope grant")
        return VerifiedMemoryPrincipal(subject_id=subject, scope_grants=tuple(sorted(grants)))

    @staticmethod
    def _decode_object(segment: str) -> dict[str, Any]:
        try:
            value = json.loads(_b64url_decode(segment))
        except AuthenticationError:
            raise
        except Exception as exc:
            raise AuthenticationError("invalid token JSON") from exc
        if not isinstance(value, dict):
            raise AuthenticationError("token segment must be a JSON object")
        return value
