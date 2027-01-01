# Apify API client for BLOOD

This unofficial client reads and writes JSON records, appends dataset items
and adds URLs to the request queue. BLOOD is pre-alpha and its TLS
implementation is unaudited. Keep this experiment off production traffic.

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

`ApifyClient.platform()` reads the run's platform credentials and default
storage IDs from the environment. The client looks for `ACTOR_DEFAULT_DATASET_ID`,
`ACTOR_DEFAULT_KEY_VALUE_STORE_ID` and `ACTOR_DEFAULT_REQUEST_QUEUE_ID`
before the corresponding `APIFY_DEFAULT_*` names. IDs and record keys accept
ASCII letters, digits, underscores and hyphens.

Only the fixed HTTPS origin `api.apify.com` can receive a bearer header.
Loopback clients use no credentials. Requests reject redirects and non-2xx
responses. Errors omit server response bodies. The client does not retry writes.

## Run the tests

Run `CONTAINER_ENGINE=podman scripts/test.sh` from this directory. The first
image build fetches the pinned compiler and dependencies. Test containers
have no external network access and require no account or credentials.

The [Apify API v2 reference](https://docs.apify.com/api/v2) defines the HTTP
operations. The [Rust client](https://github.com/apify/apify-client-rust)
informed the resource design. See [NOTICE](NOTICE) and [LICENSE](LICENSE).
