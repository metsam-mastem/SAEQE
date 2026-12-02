# Local Self-Hosted SAEQE Runtime — Quickstart

**Status:** local development bootstrap; not a production deployment recipe.

## Requirements

- Python 3.12 or newer.
- A trusted Core issuer that can mint HS256 JWTs for audience `saeqe-memory` with exact `scope_grants`.
- At least 32 bytes of shared HMAC key material, injected through the host environment/secret manager.
- Optional OpenAI-compatible model endpoint (for example, a self-hosted endpoint); model credentials are injected at runtime.

## Install

```bash
python -m venv .venv
. .venv/bin/activate
pip install -r requirements-runtime.txt
```

Set the required environment variables:

```bash
export SAEQE_CORE_ISSUER='https://your-core-issuer.example'
export SAEQE_CORE_HS256_SECRET='replace-with-at-least-32-random-bytes-from-a-secret-manager'
export SAEQE_DB_PATH='./var/saeqe.sqlite3'
export SAEQE_BIND_HOST='127.0.0.1'
export SAEQE_PORT='8765'
```

Optional model adapter:

```bash
export SAEQE_MODEL_BASE_URL='http://127.0.0.1:11434/v1'
export SAEQE_MODEL_NAME='your-model-name'
# export SAEQE_MODEL_API_KEY='...' only when required by the provider
```

Run the development server:

```bash
PYTHONPATH=src python scripts/run_local.py
```

Open `http://127.0.0.1:8765/healthz` for the liveness response. All Memory and NEXUS routes require a valid Core-issued bearer token. This project does not issue login tokens.

## Runtime configuration

| Variable | Required | Purpose |
|---|---|---|
| `SAEQE_CORE_ISSUER` | Yes | Exact trusted JWT issuer |
| `SAEQE_CORE_HS256_SECRET` | Yes | Shared secret with Core; 32+ bytes |
| `SAEQE_MEMORY_AUDIENCE` | No | Defaults to `saeqe-memory` |
| `SAEQE_DB_PATH` | No | Defaults to `./var/saeqe.sqlite3` |
| `SAEQE_BIND_HOST` | No | Defaults to loopback `127.0.0.1` |
| `SAEQE_PORT` | No | Defaults to `8765` |
| `SAEQE_MODEL_BASE_URL` | Optional pair | OpenAI-compatible endpoint base URL |
| `SAEQE_MODEL_NAME` | Optional pair | Model identifier |
| `SAEQE_MODEL_API_KEY` | No | Provider secret, if required |
| `SAEQE_MODEL_TIMEOUT_SECONDS` | No | Defaults to 30 seconds |

## Production blockers

The included `wsgiref` server is development-only. Before production, deploy behind TLS using a hardened WSGI server, configure the actual Core issuer and key rotation/revocation, add rate limiting and monitoring, complete primary-database encryption and backup policy, validate the approval service, and run a restore/disaster-recovery exercise. No external model is configured by default. No channel adapter or arbitrary tool execution is enabled.
