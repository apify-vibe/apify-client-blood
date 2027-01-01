"""Verify the example's HTTP requests in an offline loopback namespace."""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer


summary = {"lines": 2, "bytes": 10}
expected = [
    ("GET", "/v2/key-value-stores/kv/records/INPUT", None),
    ("POST", "/v2/datasets/ds/items", summary),
    ("PUT", "/v2/key-value-stores/kv/records/OUTPUT", summary),
]


class Fixture(BaseHTTPRequestHandler):
    def handle_call(self):
        body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        request = self.command, self.path, json.loads(body) if body else None
        if (
            "Authorization" in self.headers
            or "Proxy-Authorization" in self.headers
            or (body and self.headers.get_content_type() != "application/json")
            or not expected
            or request != expected[0]
        ):
            self.send_error(400)
            return
        expected.pop(0)
        payload = json.dumps({"text": "Apify\nčaj"}).encode() if self.command == "GET" else b""
        self.send_response(200 if payload else 201)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    do_GET = do_POST = do_PUT = handle_call

    def log_message(self, *args):
        pass


with HTTPServer(("127.0.0.1", 8080), Fixture) as server:
    server.timeout = 45
    print("ready", flush=True)
    while expected:
        before = len(expected)
        server.handle_request()
        if len(expected) == before:
            raise SystemExit("Missing or unexpected request")
    print("Verified INPUT, the dataset row and OUTPUT")
