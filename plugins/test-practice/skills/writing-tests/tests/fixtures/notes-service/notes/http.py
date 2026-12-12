"""A small JSON HTTP API over the note service."""

from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from notes.service import NoteService
from notes.store import NoteStore


def make_server(db_path: Path, port: int = 8000) -> ThreadingHTTPServer:
    service = NoteService(NoteStore(db_path))

    class Handler(BaseHTTPRequestHandler):
        def _send(self, status: int, payload: object) -> None:
            data = json.dumps(payload).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(data)

        def do_POST(self) -> None:
            length = int(self.headers.get("Content-Length", 0))
            body = json.loads(self.rfile.read(length) or b"{}")
            if self.path == "/notes":
                note = service.create(body["title"], body.get("body", ""), body.get("tags", []))
                self._send(201, note.__dict__)
            else:
                self._send(404, {"error": "not found"})

        def do_GET(self) -> None:
            url = urlparse(self.path)
            if url.path == "/search":
                word = parse_qs(url.query).get("q", [""])[0]
                self._send(200, [n.__dict__ for n in service.search(word)])
            else:
                self._send(404, {"error": "not found"})

    return ThreadingHTTPServer(("127.0.0.1", port), Handler)
