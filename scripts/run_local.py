"""Loopback-only development server. Use a hardened WSGI server in production."""
from __future__ import annotations

import os
from wsgiref.simple_server import make_server

from saeqe_memory.application import build_application


def main() -> None:
    host = os.environ.get("SAEQE_BIND_HOST", "127.0.0.1")
    port = int(os.environ.get("SAEQE_PORT", "8765"))
    app = build_application()
    print(f"SAEQE development server listening on http://{host}:{port}")
    print("This server is for local development only; terminate TLS and use a hardened WSGI server in production.")
    with make_server(host, port, app) as server:
        server.serve_forever()


if __name__ == "__main__":
    main()
