#!/usr/bin/env bash
# Opt-in only. Do not pass credentials on the command line or to the image build.
set +x
set -euo pipefail
if [[ $# != 0 || -z ${APIFY_TOKEN:-} ]]; then
    echo 'Expected APIFY_TOKEN in the environment and no arguments.' >&2
    exit 2
fi
export -n APIFY_TOKEN
cd "$(dirname "${BASH_SOURCE[0]}")/.."
engine=${CONTAINER_ENGINE:-podman}
case "$engine" in
    podman|docker) ;;
    *) echo 'Expected podman or docker.' >&2; exit 2 ;;
esac
image=$("$engine" build -q --target smoke -f Containerfile .)

# The client requires three default storage IDs even for account-level reads.
# None of these placeholders is used in a request.
export APIFY_TOKEN
status=0
output=$("$engine" run --rm --init --read-only --cap-drop ALL \
    --security-opt no-new-privileges --memory 512m --cpus 1 --pids-limit 128 \
    -e APIFY_TOKEN -e ACTOR_DEFAULT_DATASET_ID=unused \
    -e ACTOR_DEFAULT_KEY_VALUE_STORE_ID=unused -e ACTOR_DEFAULT_REQUEST_QUEUE_ID=unused \
    "$image" 2>/dev/null) || status=$?
unset APIFY_TOKEN

# Fail closed on unexpected output, including diagnostics from the engine.
reason='HTTP [1-5][0-9][0-9]|request failed|invalid JSON|expected user data|expected items array'
pattern='^'
for label in user actors store datasets; do
    if [[ $label != user ]]; then pattern+=$'\n'; fi
    pattern+="(PASS $label|FAIL $label ($reason))"
done
if [[ ! $output =~ $pattern$ ]]; then
    echo 'Smoke runner failed before producing a complete report.' >&2
    exit 2
fi
printf '%s\n' "$output"
exit "$status"
