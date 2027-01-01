"""Exercise the launcher and its compiled client in the offline test container."""
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import subprocess
import tempfile
import threading


paths = [
    "/v2/users/me",
    "/v2/actors?limit=1",
    "/v2/store?search=crawler&limit=1",
    "/v2/datasets?limit=1",
]
page = b'{"data":{"items":[]}}'
success = [(200, b'{"data":{"username":"hidden-body"}}')] + [(200, page)] * 3
mixed = [(401, b"hidden-body"), (302, b""), (200, b"invalid"), (200, page)]
report = "PASS user\nPASS actors\nPASS store\nPASS datasets\n"


class Fixture(BaseHTTPRequestHandler):
    def handle_call(self):
        requests.append((self.command, self.path, "Authorization" in self.headers))
        status, body = responses.pop(0) if responses else (500, b"")
        self.send_response(status)
        if status == 302:
            self.send_header("Location", "http://127.0.0.1:8080/redirected")
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    do_GET = do_POST = do_PUT = do_PATCH = do_DELETE = do_HEAD = handle_call

    def log_message(self, *args):
        pass


with tempfile.TemporaryDirectory() as directory:
    # Check token forwarding by name. Strip the synthetic marker before exec.
    engine = Path(directory) / "podman"
    engine.write_text("""#!/usr/bin/env bash
set -eu
[[ "$*" != *offline-marker* ]]
if [[ $1 == build ]]; then
    [[ ! -v APIFY_TOKEN && "$*" == *"--target smoke"* ]]
    echo test-image
    exit 0
fi
[[ $1 == run && "$*" == *"-e APIFY_TOKEN "* && "${!#}" == test-image ]]
[[ ${APIFY_TOKEN:-} == offline-marker ]]
unset APIFY_TOKEN
export SMOKE_OFFLINE=1
exec live-smoke
""")
    engine.chmod(0o700)
    env = {"PATH": directory + os.pathsep + os.environ["PATH"]}

    def run():
        return subprocess.run(
            ["bash", "-x", "scripts/live-smoke.sh"], env=env,
            capture_output=True, text=True, timeout=15,
        )

    missing = run()
    assert missing.returncode == 2 and not missing.stdout
    env["APIFY_TOKEN"] = "offline-marker"
    with HTTPServer(("127.0.0.1", 8080), Fixture) as server:
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        for replies, expected, code in [
            (success, report, 0),
            (mixed, report.replace("PASS", "FAIL", 3), 1),
        ]:
            responses = replies.copy()
            requests = []
            result = run()
            assert requests == [("GET", path, False) for path in paths]
            assert result.returncode == code and result.stdout == expected
            assert result.stderr == "+ set +x\n"
        server.shutdown()
        thread.join()
print("OK: live smoke, four GETs, no redirects or response output")
