# Apify API client for BLOOD

Use this client to manage Apify Actor runs, builds, webhooks, and storage
through Apify API v2. It's an unofficial experimental fork of the client
from [Crawlee in BLOOD](https://github.com/apify-vibe/crawlee-blood),
licensed under [Apache-2.0](LICENSE). See [NOTICE](NOTICE) for credits to
Crawlee and Apify, including Apify's OpenAPI schema and Rust client.

**BLOOD is pre-alpha. Its cryptography and TLS implementations are unaudited.**
Keep this client off production traffic.

The [example Actor](.actor/README.md) compiles the client into a nonroot
container. It reads text from `INPUT` and saves line and byte counts to
the default dataset and the `OUTPUT` record. Run its offline smoke test
from the repository root.

## Call an operation in the pinned API schema

The [coverage table](docs/coverage.md) lists all 243 operations in the pinned
Apify OpenAPI v2 schema. Call the method on `ApifyClient` with the arguments
shown, followed by optional `ApiOptions`. Each returns an `http.ClientResponse`
with status, headers, and body bytes. Decode JSON with
`response.json<std.json.Value>()?` to keep the full envelope.

```blood
let client = apify_client.ApifyClient.loopback(8080)
let query = apify_client.ApiOptions { query: [("limit", "10"), ("desc", "1")] }
let page = client.actor_tasks_get(query)?
let input = apify_client.ApiOptions { body: .Json(std.json.Value.Null) }
let record = client.key_value_store_record_put("kv", "key with spaces", input)?
```

Pass unescaped path segments and query pairs. The client encodes them.
Use `u64` for `lock_secs` and strings for the other positional arguments.
Supply a body for operations that require one. Use `.Bytes { content_type, data }`
for binary uploads, with optional `content_encoding` for compressed data.
Set `timeout_ms` and `max_response_bytes` in the options to override HTTP defaults.
Responses are buffered. Record downloads may return a 302 with a Location
header. The client leaves that URL for the caller to handle.

## Use the default storages

The example uses a local stub on port 8080. It reads a JSON object and
saves it as a dataset row. The [tests](client/tests/storage_tests.blood)
start their own stub on an available port.

```blood
let client = apify_client.ApifyClient.loopback(8080)
let input = client.get_record("INPUT")?
client.push_data(input)?
client.set_record("OUTPUT", input)?
client.add_request("https://example.org/", "example")?
```

`ApifyClient.platform()` requires `APIFY_TOKEN` and all three default storage
IDs, even for an account read. The client looks for `ACTOR_DEFAULT_DATASET_ID`,
`ACTOR_DEFAULT_KEY_VALUE_STORE_ID`, and `ACTOR_DEFAULT_REQUEST_QUEUE_ID`
before the corresponding `APIFY_DEFAULT_*` names. Default IDs and record keys
in the storage helpers accept ASCII letters, digits, underscores, and hyphens.
For keys with spaces, use the raw API methods shown above.

Only the fixed HTTPS origin `api.apify.com` can receive a bearer header.
Loopback clients use no credentials. Requests reject non-2xx responses except
for the record downloads above and the queue lookup below. Errors omit server response bodies.
The client does not retry writes.

## Choose a storage by ID or name

Pass an ID, `owner/name` or `owner~name` to any of these methods.
For your own storage, use `~name`. The client rejects `/name`.
Call `get()` on the returned handle to read the storage metadata.

| Handle | Read | Write |
|---|---|---|
| `client.dataset(id)` | `list_items(offset, limit)` returns a JSON array | `push_data(item)` accepts one object or an array of objects |
| `client.key_value_store(id)` | `get_record(key)` returns the JSON value. `list_keys(limit, exclusive_start_key)` returns a page of keys | `set_record(key, value)` stores JSON |
| `client.request_queue(id)` | `head(limit)` and `list_requests(limit, cursor)` return pages of requests | `add_request(url, unique_key)` returns the request ID and duplicate status |

List methods default to 100 entries. Start at offset 0 for datasets.
For key-value stores and queues, omit the cursor on the first call.
Pass `.Some(nextExclusiveStartKey)` or `.Some(nextCursor)` from the last
response to get the next page. The default queue shortcut
`client.add_request(url, unique_key)` discards the response body.

Use the `requestId` from `queue.add_request(url, unique_key)` to read one
request with `queue.get_request(request_id)`. It returns `.Some(request)`
with the full request object, or `.None` if the API returns 404 for the queue
or request. The raw `client.request_queue_request_get(queue_id, request_id)`
method still reports a 404 as an error.

## Work with Actors, runs, and builds

Select an Actor by ID, `owner/name`, `owner~name` or `~name` for your own Actor.
Actor and storage owners may include dots, as in `jane.doe/my-actor`.
The client sends both `jane.doe/my-actor` and `jane.doe~my-actor` to
[`/v2/actors`](https://docs.apify.com/api/v2/actor-get) as `jane.doe~my-actor`.
Resource handles borrow the client. Keep it alive while using them.

```blood
let actor = client.actor("owner/name")
let runs = actor.runs(0, 10)?
let builds = actor.builds(0, 10)?
let log = client.log("buildOrRunId").get()?
```

| Handle | Operations |
|---|---|
| `client.actor(id)` | `get()`, `start(input)`, `build(version)`, `runs()`, `builds()` |
| `client.run(id)` | `get()`, `update(fields)`, `abort(gracefully)`, `resurrect()`, `charge(...)`, `metamorph(...)`, `reboot()` |
| `client.build(id)` | `get()` |
| `client.log(build_or_run_id)` | `get()` returns the log as text |
| `client.webhook(id)` | `get()` |

Use `client.create_webhook(config)` with a JSON object. To page through
collections, call `list_actors`, `list_runs`, `list_builds` or `list_webhooks`
on the client. These methods and the Actor's `runs` and `builds` accept
an offset and limit. They default to 0 and 100 and accept up to 1,000 per page.
The client returns the API's `data` object, including pagination fields.

## Manage the current Actor run

Call `client.metamorph(run_id, target_actor_id, input, build)` to switch
Actors. Pass `.Some("beta")` for a specific build tag or omit `build`
for the target Actor's default build.
`client.reboot(run_id)` restarts the container. Both return the run object.
Persist any state you need before either call.

For pay-per-event Actors, `client.charge(run_id, event_name, count, idempotency_key)`
submits one event batch. Supply a fifth argument, `.Some(request_id)`, for
a multi-tenant Server Actor. Check the run's budget before charging and use
a fresh key for each new batch. See the [charge endpoint](https://docs.apify.com/api/v2/post-charge-run)
for platform rules.

## Run the tests

Run `CONTAINER_ENGINE=podman scripts/test.sh` from this directory. The first
image build fetches the pinned compiler and dependencies. Test containers
have no external network access and require no account or credentials.

The [loopback tests](client/tests/openapi_tests.blood) check HTTP routing and
transport for all 243 operations. Apify enforces request schemas and permissions.
The offline suite also tests both live scripts against local fixtures.

The suite runs `python3 scripts/openapi.py --check` before compilation.
It checks the schema digest, each public operation and the generated tests
and coverage table. To update the pin, review the new schema, replace
`spec/openapi.json`, update `PIN` in the generator and run
`python3 scripts/openapi.py` in the build container. To repeat the peer
comparison, pass `--check --peers JS_ROOT PY_ROOT` with the two source
directories at the revisions in the coverage table.

## Check the live API

For a separate live check, run `scripts/live-smoke.sh` with `APIFY_TOKEN` in
the environment. Use a test account with read access. The script builds the
BLOOD client with Podman and passes the token only to the running container.

The client sends four GET requests to `api.apify.com`. It reads the current
account, lists Actors, searches Apify Store for `crawler` and lists datasets.
Each list requests one result. Expect one `PASS` or `FAIL` per call and a
nonzero exit code if any check fails. The script omits response bodies.

For broader coverage, run `scripts/live-verify.sh` with `APIFY_TOKEN` in the
environment. By default it reads the current account and sends ten list
requests with `limit=1`. These cover Actors, Apify Store, datasets, key-value
stores, request queues, runs, builds, webhooks, tasks, and schedules.

Pass `--write` to create one dataset, one key-value store, and one request
queue with names starting with `blood-live-verify-`. The script checks writes
and reads, including JSON and text records and duplicate queue requests.
Once it has a storage ID, it attempts deletion even if a later check fails.

A 4xx response to a create request reports `FAIL` for the write and `SKIP`
for cleanup. If the outcome is unclear, the script repeats the named POST
once to recover the ID. Check the printed storage name after any skipped
or failed cleanup.

The live run at [44d0f30](https://github.com/apify-vibe/apify-client-blood/commit/44d0f309f00e5abb92f75e919a9cb3b1bb367369)
passed 11 read checks and all 17 checks with `--write`, using a pinned public
IP for the API. These scripts cover only part of the schema. They don't
start Actor runs or builds, submit charges, or create webhooks.

The [Apify API v2 reference](https://docs.apify.com/api/v2) defines the HTTP
operations. The [Rust client](https://github.com/apify/apify-client-rust)
informed the resource design.
