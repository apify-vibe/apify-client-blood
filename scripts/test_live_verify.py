"""Exercise scripts/live-verify.sh and compiled live-verify in the offline test container."""
import json
import os
import re
import subprocess
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit


READ_PATHS = [
    "/v2/users/me",
    "/v2/actors?limit=1",
    "/v2/store?search=crawler&limit=1",
    "/v2/datasets?limit=1",
    "/v2/key-value-stores?limit=1",
    "/v2/request-queues?limit=1",
    "/v2/actor-runs?limit=1",
    "/v2/actor-builds?limit=1",
    "/v2/webhooks?limit=1",
    "/v2/actor-tasks?limit=1",
    "/v2/schedules?limit=1",
]
READ_LABELS = [
    "read_user", "read_actors", "read_store", "read_datasets", "read_kvs", "read_queues",
    "read_runs", "read_builds", "read_webhooks", "read_tasks", "read_schedules",
]
WRITE_LABELS = [
    "write_dataset", "cleanup_dataset",
    "write_kvs", "cleanup_kvs",
    "write_queue", "cleanup_queue",
]
PASS_READS = "".join(f"PASS {label}\n" for label in READ_LABELS)
PASS_ALL = PASS_READS + "".join(f"PASS {label}\n" for label in WRITE_LABELS)
NAME_RE = re.compile(r"^blood-live-verify-(ds|kv|rq)-[0-9a-f]{16}$")


class MockApify:
    """Stateful loopback Apify API v2 mock with injectable mid-run faults."""

    def __init__(self, read_overrides=None, fail_on=None):
        self.read_overrides = dict(read_overrides or {})
        self.fail_on = dict(fail_on or {})
        self.requests = []
        self.datasets = {}
        self.kvs = {}
        self.queues = {}
        self.deleted = {"datasets": [], "kvs": [], "queues": []}
        self.created_names = []
        self._seq = 0

    def _next_id(self, prefix):
        self._seq += 1
        return f"{prefix}-secret-id-{self._seq}"

    def handle(self, method, raw_path, headers, body):
        self.requests.append((method, raw_path, "Authorization" in headers))
        parsed = urlsplit(raw_path)
        path = parsed.path
        query = parse_qs(parsed.query)

        key = (method, path)
        if key in self.fail_on:
            status, payload = self.fail_on[key]
            return status, "application/json", payload
        if raw_path in self.read_overrides and method == "GET":
            return self.read_overrides[raw_path]

        # Account reads
        if method == "GET" and path == "/v2/users/me":
            return 200, "application/json", b'{"data":{"username":"hidden-user-secret"}}'
        if method == "GET" and raw_path in READ_PATHS:
            return 200, "application/json", b'{"data":{"items":[]}}'

        # Dataset create / get / items / delete
        if method == "POST" and path == "/v2/datasets":
            name = (query.get("name") or [""])[0]
            assert NAME_RE.match(name), f"bad dataset name: {name!r}"
            self.created_names.append(name)
            ds_id = self._next_id("ds")
            self.datasets[ds_id] = {"id": ds_id, "name": name, "items": []}
            return 201, "application/json", json.dumps({"data": {"id": ds_id, "name": name}}).encode()
        if path.startswith("/v2/datasets/"):
            parts = path.split("/")
            ds_id = parts[3]
            if ds_id not in self.datasets:
                return 404, "application/json", b'{"error":{"message":"hidden-404"}}'
            if len(parts) == 4 and method == "GET":
                return 200, "application/json", json.dumps({"data": {"id": ds_id}}).encode()
            if len(parts) == 4 and method == "DELETE":
                del self.datasets[ds_id]
                self.deleted["datasets"].append(ds_id)
                return 204, "application/json", b""
            if len(parts) == 5 and parts[4] == "items" and method == "POST":
                item = json.loads(body.decode())
                if isinstance(item, list):
                    self.datasets[ds_id]["items"].extend(item)
                else:
                    self.datasets[ds_id]["items"].append(item)
                return 201, "application/json", b""
            if len(parts) == 5 and parts[4] == "items" and method == "GET":
                return 200, "application/json", json.dumps(self.datasets[ds_id]["items"]).encode()

        # KVS create / get / keys / records / delete
        if method == "POST" and path == "/v2/key-value-stores":
            name = (query.get("name") or [""])[0]
            assert NAME_RE.match(name), f"bad kvs name: {name!r}"
            self.created_names.append(name)
            kv_id = self._next_id("kv")
            self.kvs[kv_id] = {"id": kv_id, "name": name, "records": {}}
            return 201, "application/json", json.dumps({"data": {"id": kv_id, "name": name}}).encode()
        if path.startswith("/v2/key-value-stores/"):
            parts = path.split("/")
            kv_id = parts[3]
            if kv_id not in self.kvs:
                return 404, "application/json", b'{"error":{"message":"hidden-404"}}'
            if len(parts) == 4 and method == "GET":
                return 200, "application/json", json.dumps({"data": {"id": kv_id}}).encode()
            if len(parts) == 4 and method == "DELETE":
                del self.kvs[kv_id]
                self.deleted["kvs"].append(kv_id)
                return 204, "application/json", b""
            if len(parts) == 5 and parts[4] == "keys" and method == "GET":
                items = [{"key": k, "size": len(v[1])} for k, v in sorted(self.kvs[kv_id]["records"].items())]
                return 200, "application/json", json.dumps({"data": {"items": items}}).encode()
            if len(parts) == 6 and parts[4] == "records":
                rec_key = parts[5]
                if method == "PUT":
                    ct = headers.get("Content-Type", "application/octet-stream")
                    self.kvs[kv_id]["records"][rec_key] = (ct, body)
                    return 201, "application/json", b""
                if method == "GET":
                    if rec_key not in self.kvs[kv_id]["records"]:
                        return 404, "application/json", b'{"error":{"message":"hidden-404"}}'
                    ct, data = self.kvs[kv_id]["records"][rec_key]
                    return 200, ct, data
                if method == "DELETE":
                    self.kvs[kv_id]["records"].pop(rec_key, None)
                    return 204, "application/json", b""

        # RequestQueue create / get / requests / head / delete
        if method == "POST" and path == "/v2/request-queues":
            name = (query.get("name") or [""])[0]
            assert NAME_RE.match(name), f"bad queue name: {name!r}"
            self.created_names.append(name)
            rq_id = self._next_id("rq")
            self.queues[rq_id] = {"id": rq_id, "name": name, "by_key": {}, "by_id": {}}
            return 201, "application/json", json.dumps({"data": {"id": rq_id, "name": name}}).encode()
        if path.startswith("/v2/request-queues/"):
            parts = path.split("/")
            rq_id = parts[3]
            if rq_id not in self.queues:
                return 404, "application/json", b'{"error":{"message":"hidden-404"}}'
            q = self.queues[rq_id]
            if len(parts) == 4 and method == "GET":
                return 200, "application/json", json.dumps({"data": {"id": rq_id}}).encode()
            if len(parts) == 4 and method == "DELETE":
                del self.queues[rq_id]
                self.deleted["queues"].append(rq_id)
                return 204, "application/json", b""
            if len(parts) == 5 and parts[4] == "requests" and method == "POST":
                payload = json.loads(body.decode())
                ukey = payload["uniqueKey"]
                if ukey in q["by_key"]:
                    req_id = q["by_key"][ukey]
                    present = True
                else:
                    req_id = self._next_id("req")
                    q["by_key"][ukey] = req_id
                    q["by_id"][req_id] = {"id": req_id, "url": payload["url"], "uniqueKey": ukey}
                    present = False
                return 201, "application/json", json.dumps({
                    "data": {"requestId": req_id, "wasAlreadyPresent": present, "wasAlreadyHandled": False}
                }).encode()
            if len(parts) == 5 and parts[4] in ("head", "requests") and method == "GET":
                return 200, "application/json", json.dumps({"data": {"items": list(q["by_id"].values())}}).encode()
            if len(parts) == 6 and parts[4] == "requests" and method == "GET":
                req_id = parts[5]
                if req_id not in q["by_id"]:
                    return 404, "application/json", b'{"error":{"message":"hidden-404"}}'
                return 200, "application/json", json.dumps({"data": q["by_id"][req_id]}).encode()

        return 500, "application/json", b'{"error":"unexpected-route-secret"}'


current_mock = MockApify()


class Fixture(BaseHTTPRequestHandler):
    def handle_call(self):
        length = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(length) if length else b""
        status, content_type, payload = current_mock.handle(self.command, self.path, self.headers, body)
        if status is None:
            self.wfile.write(b"HTTP/1.1 200 OK\r\nContent-Length: 100\r\n\r\nhidden-body")
            return
        self.send_response(status)
        if status == 302:
            self.send_header("Location", "http://127.0.0.1:8080/redirected")
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        if payload:
            self.wfile.write(payload)

    do_GET = do_POST = do_PUT = do_PATCH = do_DELETE = do_HEAD = handle_call

    def log_message(self, *args):
        pass


with tempfile.TemporaryDirectory() as directory:
    engine = Path(directory) / "podman"
    engine.write_text("""#!/usr/bin/env bash
set -eu
[[ "$*" != *offline-marker* ]]
if [[ $1 == build ]]; then
    [[ ! -v APIFY_TOKEN && "$*" == *"--target verify"* ]]
    echo test-verify-image
    exit 0
fi
[[ $1 == run && "$*" == *"-e APIFY_TOKEN "* && "$*" == *"-e LIVE_VERIFY_WRITE "* && "${!#}" == test-verify-image ]]
[[ ${APIFY_TOKEN:-} == offline-marker ]]
unset APIFY_TOKEN
if [[ -v FAKE_REPORT ]]; then
    echo offline-marker >&2
    echo "$FAKE_REPORT"
    exit 1
fi
export VERIFY_OFFLINE=1
exec live-verify
""")
    engine.chmod(0o700)
    env = {"PATH": directory + os.pathsep + os.environ["PATH"]}

    def run(*args):
        return subprocess.run(
            ["bash", "-x", "scripts/live-verify.sh", *args], env=env,
            capture_output=True, text=True, timeout=15,
        )

    # 1. Missing token and invalid args fail closed with exit 2.
    missing = run()
    assert missing.returncode == 2 and not missing.stdout
    env["APIFY_TOKEN"] = "offline-marker"
    bad_arg = run("--unknown")
    assert bad_arg.returncode == 2 and not bad_arg.stdout
    too_many = run("--write", "--extra")
    assert too_many.returncode == 2 and not too_many.stdout

    with HTTPServer(("127.0.0.1", 8080), Fixture) as server:
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()

        # 2. Read-only mode: exactly 11 GETs, zero writes, no auth header on loopback.
        current_mock = MockApify()
        res = run()
        assert res.returncode == 0, (res.returncode, res.stdout, res.stderr)
        assert res.stdout == PASS_READS
        assert res.stderr == "+ set +x\n"
        assert current_mock.requests == [("GET", path, False) for path in READ_PATHS]
        assert not current_mock.created_names

        # 3. Read failure redaction: HTTP 401, 302 redirect, invalid JSON, truncated body.
        current_mock = MockApify(read_overrides={
            "/v2/users/me": (401, "application/json", b'{"error":"secret-token-leak"}'),
            "/v2/actors?limit=1": (302, "application/json", b""),
            "/v2/store?search=crawler&limit=1": (200, "application/json", b"not-json-secret"),
            "/v2/schedules?limit=1": (None, "application/json", b""),
        })
        res = run()
        assert res.returncode == 1
        expected = PASS_READS.replace(
            "PASS read_user", "FAIL read_user HTTP 401"
        ).replace(
            "PASS read_actors", "FAIL read_actors HTTP 302"
        ).replace(
            "PASS read_store", "FAIL read_store invalid JSON"
        ).replace(
            "PASS read_schedules", "FAIL read_schedules request failed"
        )
        assert res.stdout == expected, res.stdout
        assert "secret" not in res.stdout and "offline-marker" not in res.stdout

        # 4. Full --write happy path: 3 ephemeral storages created, verified, and deleted.
        current_mock = MockApify()
        res = run("--write")
        assert res.returncode == 0, (res.returncode, res.stdout, res.stderr)
        assert res.stdout == PASS_ALL, res.stdout
        assert res.stderr == "+ set +x\n"
        assert len(current_mock.created_names) == 3
        assert len(set(current_mock.created_names)) == 3
        assert not current_mock.datasets and not current_mock.kvs and not current_mock.queues
        assert len(current_mock.deleted["datasets"]) == 1
        assert len(current_mock.deleted["kvs"]) == 1
        assert len(current_mock.deleted["queues"]) == 1
        assert all(not auth for _, _, auth in current_mock.requests)
        assert "secret" not in res.stdout and "blood-live-verify" not in res.stdout

        # 5. Mid-run 500 during dataset/KVS/queue ops MUST still run unconditional DELETE cleanup.
        current_mock = MockApify(fail_on={
            ("POST", "/v2/datasets/ds-secret-id-1/items"): (500, b'{"error":"secret-ds-500"}'),
            ("PUT", "/v2/key-value-stores/kv-secret-id-2/records/probe-text"): (500, b'{"error":"secret-kv-500"}'),
            ("GET", "/v2/request-queues/rq-secret-id-3/head"): (500, b'{"error":"secret-rq-500"}'),
        })
        res = run("--write")
        assert res.returncode == 1, (res.returncode, res.stdout, res.stderr)
        expected_mid_fail = (
            PASS_READS
            + "FAIL write_dataset HTTP 500\nPASS cleanup_dataset\n"
            + "FAIL write_kvs HTTP 500\nPASS cleanup_kvs\n"
            + "FAIL write_queue HTTP 500\nPASS cleanup_queue\n"
        )
        assert res.stdout == expected_mid_fail, res.stdout
        assert not current_mock.datasets and not current_mock.kvs and not current_mock.queues
        assert current_mock.deleted == {
            "datasets": ["ds-secret-id-1"],
            "kvs": ["kv-secret-id-2"],
            "queues": ["rq-secret-id-3"],
        }
        assert "secret" not in res.stdout

        # 6. Create failure reports FAIL write_* + SKIP cleanup_* and sends no DELETE.
        current_mock = MockApify(fail_on={
            ("POST", "/v2/datasets"): (403, b'{"error":"secret-403"}'),
        })
        res = run("--write")
        assert res.returncode == 1
        assert "FAIL write_dataset HTTP 403\nSKIP cleanup_dataset\n" in res.stdout, res.stdout
        assert "PASS write_kvs\nPASS cleanup_kvs\nPASS write_queue\nPASS cleanup_queue\n" in res.stdout
        assert not current_mock.deleted["datasets"]
        assert len(current_mock.deleted["kvs"]) == 1 and len(current_mock.deleted["queues"]) == 1

        server.shutdown()
        thread.join()

    # 7. Fail-closed output validation rejects leaked secrets or malformed lines.
    for bad_line in [
        "FAIL read_user",
        "FAIL read_user HTTP 401 offline-marker",
        "PASS read_user hidden-body",
        "FAIL read_user invalid JSON\noffline-marker",
    ]:
        env["FAKE_REPORT"] = PASS_READS.replace("PASS read_user", bad_line)
        invalid = run()
        assert invalid.returncode == 2 and not invalid.stdout
        assert invalid.stderr == "+ set +x\nVerify runner failed before producing a complete report.\n"

print("OK: live verify, 11 reads, 3 ephemeral write+cleanup lifecycles, unconditional DELETE on 500, redacted output")
