# BLOOD API client example Actor

Build from the repository root. The Dockerfile checks the compiler digest, fetches locked dependencies and builds a release binary offline. The runtime starts it as UID 1000.

```sh
podman build -t localhost/apify-client-blood-example -f .actor/Dockerfile .
```

## Check locally

The Python fixture listens on loopback in an isolated network namespace. The Actor shares only that network. The fixture checks the input read and both writes and rejects authorization headers. Its timeout is 45 seconds.

```sh
set -e
server=$(podman run --rm --init --read-only --cap-drop ALL --security-opt no-new-privileges --memory 512m --cpus 1 --pids-limit 128 --tmpfs /tmp:rw,nosuid,nodev,size=64m --network none --user 1000:1000 -d -v "$PWD/.actor/fixture.py:/fixture.py:ro" docker.io/library/python:3.14-slim python -u /fixture.py)
for delay in 1 2 3 4 5; do
    if podman logs "$server" | grep -q '^ready'; then break; fi
    sleep 1
done
podman run --rm --init --read-only --cap-drop ALL --security-opt no-new-privileges --memory 512m --cpus 1 --pids-limit 128 --tmpfs /tmp:rw,nosuid,nodev,size=64m --network "container:$server" -e EXAMPLE_LOOPBACK=http://127.0.0.1:8080 localhost/apify-client-blood-example
```

## Check an Apify run

Select this repository root as the Actor source. Use the prefilled input.

```json
{"text":"Apify\nčaj"}
```

Expect one dataset row and an identical `OUTPUT` record, `{"lines":2,"bytes":10}`. On Apify the client uses the run’s default storages and ignores the local fixture.

The Actor logs completion without printing input. BLOOD is pre-alpha and its crypto and TLS implementations are unaudited.
