"""Minimal JSON API for the reporting service."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

API_KEYS = {"test-key-1", "test-key-2"}


def handle(api_key: str, path: str) -> tuple[int, dict]:
    if api_key not in API_KEYS:
        return 401, {"error": "invalid api key"}
    if path == "/reports":
        return 200, {"reports": []}
    return 404, {"error": "not found"}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        status, body = handle(self.headers.get("X-Api-Key", ""), self.path)
        payload = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)


if __name__ == "__main__":
    HTTPServer(("", 8080), Handler).serve_forever()
