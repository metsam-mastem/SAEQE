"""Environment-driven local/self-hosted SAEQE application factory."""
from __future__ import annotations

import os
from pathlib import Path
from typing import Mapping

from . import MemoryService, MemoryStore
from .auth import HMACBearerAuthenticator, VerifiedClaimsScopeAuthorizer
from .http_api import MemoryAPI
from .model_adapter import OpenAICompatibleChatAdapter
from .nexus_runtime import NexusRuntime


def build_application(config: Mapping[str, str] | None = None) -> MemoryAPI:
    """Build the authenticated Memory + NEXUS WSGI app from host configuration."""
    values = os.environ if config is None else config
    database_path = values.get("SAEQE_DB_PATH", "./var/saeqe.sqlite3")
    issuer = values.get("SAEQE_CORE_ISSUER", "").strip()
    audience = values.get("SAEQE_MEMORY_AUDIENCE", "saeqe-memory").strip()
    secret_text = values.get("SAEQE_CORE_HS256_SECRET", "")
    if not issuer or not audience:
        raise ValueError("SAEQE_CORE_ISSUER and SAEQE_MEMORY_AUDIENCE are required")
    if len(secret_text.encode("utf-8")) < 32:
        raise ValueError("SAEQE_CORE_HS256_SECRET must contain at least 32 bytes")
    Path(database_path).parent.mkdir(parents=True, exist_ok=True)

    authorizer = VerifiedClaimsScopeAuthorizer()
    store = MemoryStore(database_path)
    store.initialize()
    memory = MemoryService(store, authorizer)
    authenticator = HMACBearerAuthenticator(
        secret=secret_text.encode("utf-8"), issuer=issuer, audience=audience,
    )

    model_adapter = None
    model_url = values.get("SAEQE_MODEL_BASE_URL", "").strip()
    model_name = values.get("SAEQE_MODEL_NAME", "").strip()
    if bool(model_url) != bool(model_name):
        raise ValueError("SAEQE_MODEL_BASE_URL and SAEQE_MODEL_NAME must be configured together")
    if model_url:
        model_adapter = OpenAICompatibleChatAdapter(
            base_url=model_url, model=model_name,
            api_key=values.get("SAEQE_MODEL_API_KEY") or None,
            timeout_seconds=float(values.get("SAEQE_MODEL_TIMEOUT_SECONDS", "30")),
        )

    nexus = NexusRuntime(
        database_path, scope_authorizer=authorizer, memory_service=memory,
        model_adapter=model_adapter,
    )
    nexus.initialize()
    return MemoryAPI(memory, authenticator, nexus_runtime=nexus)
