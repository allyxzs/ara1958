"""Local HTTP server (stdlib only), bound to 127.0.0.1:19580."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

from .core import demo_json, run_json
from .web import PAGINA

PORTA = 19580


def health_json():
    return '{"ok":true,"agente":"ara1958","porta":19580}'


def handle(method, path, body):
    if method == "GET" and path == "/":
        return 200, "text/html; charset=utf-8", PAGINA
    if method == "GET" and path == "/api/health":
        return 200, "application/json", health_json()
    if method == "GET" and path == "/api/demo":
        return 200, "application/json", demo_json()
    if method == "POST" and path == "/api/blend":
        try:
            return 200, "application/json", run_json(body)
        except ValueError as e:
            return 400, "application/json", json.dumps({"error": str(e)})
    return 404, "application/json", '{"error":"not found"}'


class Handler(BaseHTTPRequestHandler):
    def _reply(self, method):
        length = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(length).decode("utf-8", "replace") if length else ""
        status, ctype, payload = handle(method, self.path.split("?")[0], body)
        data = payload.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        self._reply("GET")

    def do_POST(self):
        self._reply("POST")

    def log_message(self, *args):
        pass


def serve():
    print(f"ara1958 at http://127.0.0.1:{PORTA}")
    HTTPServer(("127.0.0.1", PORTA), Handler).serve_forever()
