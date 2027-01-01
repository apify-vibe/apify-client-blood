#!/usr/bin/env bash
# Opt-in live verification of Apify API reads and optional ephemeral storage writes.
# Do not pass credentials on the command line or to the image build.
set +x
set -euo pipefail

write_mode=0
if [[ $# == 1 && $1 == --write ]]; then
    write_mode=1
elif [[ $# != 0 ]]; then
    echo 'Usage: scripts/live-verify.sh [--write]' >&2
    exit 2
fi
if [[ -z ${APIFY_TOKEN:-} ]]; then
    echo 'Expected APIFY_TOKEN in the environment.' >&2
    exit 2
fi
export -n APIFY_TOKEN
cd "$(dirname "${BASH_SOURCE[0]}")/.."
engine=${CONTAINER_ENGINE:-podman}
case "$engine" in
    podman|docker) ;;
    *) echo 'Expected podman or docker.' >&2; exit 2 ;;
esac
image=$("$engine" build -q --target verify -f Containerfile .)

# The client requires three default storage IDs even for account-level reads.
# None of these placeholders is used in a request.
export APIFY_TOKEN
export LIVE_VERIFY_WRITE="$write_mode"
status=0
output=$("$engine" run --rm --init --read-only --cap-drop ALL \
    --security-opt no-new-privileges --memory 512m --cpus 1 --pids-limit 128 \
    -e APIFY_TOKEN -e LIVE_VERIFY_WRITE -e ACTOR_DEFAULT_DATASET_ID=unused \
    -e ACTOR_DEFAULT_KEY_VALUE_STORE_ID=unused -e ACTOR_DEFAULT_REQUEST_QUEUE_ID=unused \
    "$image" 2>/dev/null) || status=$?
unset APIFY_TOKEN
unset LIVE_VERIFY_WRITE

# Fail closed on unexpected output, including diagnostics from the engine.
reason='HTTP [1-5][0-9][0-9]|request failed|invalid JSON|expected user data|expected items array|expected data object|expected storage id|unexpected metadata|unexpected item data|unexpected record data|expected key in list|expected request id|unexpected duplicate flag|expected request in queue|expected 204'
read_labels=(
    read_user read_actors read_store read_datasets read_kvs read_queues
    read_runs read_builds read_webhooks read_tasks read_schedules
)
pattern='^'
first=1
for label in "${read_labels[@]}"; do
    if [[ $first == 0 ]]; then pattern+=$'\n'; fi
    first=0
    pattern+="(PASS $label|FAIL $label ($reason))"
done
if [[ $write_mode == 1 ]]; then
    for spec in \
        "write_dataset cleanup_dataset blood-live-verify-ds-[0-9a-f]{16}" \
        "write_kvs cleanup_kvs blood-live-verify-kv-[0-9a-f]{16}" \
        "write_queue cleanup_queue blood-live-verify-rq-[0-9a-f]{16}"
    do
        read -r write_label cleanup_label name_re <<< "$spec"
        pattern+=$'\n'"(PASS $write_label|FAIL $write_label ($reason))"
        pattern+=$'\n'"(PASS $cleanup_label|SKIP $cleanup_label $name_re|FAIL $cleanup_label ($reason) $name_re)"
    done
fi
if [[ ! $output =~ $pattern$ ]]; then
    echo 'Verify runner failed before producing a complete report.' >&2
    exit 2
fi
printf '%s\n' "$output"
exit "$status"
