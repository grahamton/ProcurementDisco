import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse

from orchestrator.logger import get_logger
from orchestrator.router import Orchestrator

_log = get_logger("orchestrator.api_server")

_BASE_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
_orchestrator = Orchestrator(_BASE_PATH)


class ApiHandler(BaseHTTPRequestHandler):
    def _send(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        self._send(204, {})

    def do_POST(self):
        parsed = urlparse(self.path)
        if parsed.path != "/api/chat":
            self._send(404, {"error": "Not found"})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            payload = json.loads(self.rfile.read(length) or b"{}")
        except json.JSONDecodeError:
            self._send(400, {"error": "Invalid JSON"})
            return
        prompt = payload.get("prompt", "").strip()
        if not prompt:
            self._send(400, {"error": "Prompt is required"})
            return
        _log.info("POST /api/chat prompt_length=%d", len(prompt))
        try:
            result = _orchestrator.handle(prompt)
            self._send(200, result)
        except Exception:
            _log.error("unhandled_error", exc_info=True)
            self._send(500, {"error": "Internal server error"})


def run(host="127.0.0.1", port=8000):
    server = HTTPServer((host, port), ApiHandler)
    _log.info("server listening host=%s port=%d", host, port)
    server.serve_forever()


if __name__ == "__main__":
    run()
