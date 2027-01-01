# Apify API coverage

All 243 HTTP operations on 142 paths in the [official OpenAPI file](https://docs.apify.com/api/openapi.json) have a public BLOOD method and a loopback test. Each verb counts separately, including aliases and HEAD.

- [Pinned schema](../spec/openapi.json) v2-2026-12-18T135643Z, SHA-256 `dd60892dbe3116503cea1bdbada817dd7b31e122d017823c05fd22a5f9af18f6`
- [JavaScript client](https://github.com/apify/apify-client-js/tree/de6b6304447a8483d21cc7d16521228c35c5cc41/src/resource_clients) `de6b6304447a8483d21cc7d16521228c35c5cc41`
- [Python client](https://github.com/apify/apify-client-python/tree/f1b53870bb774501f34c91d2a5ebe1439081fa78/src/apify_client/_resource_clients) `f1b53870bb774501f34c91d2a5ebe1439081fa78`

The [JavaScript path types](https://github.com/apify/apify-client-js/blob/de6b6304447a8483d21cc7d16521228c35c5cc41/src/generated/api.ts) provide a second check on the operation IDs, paths and verbs. The last two columns identify related methods in each resource client by source file and function. Some use a different URL or verb for the same action. A blank entry means no direct resource counterpart was identified. The BLOOD methods cover those routes too.

[Method definitions](../client/openapi.blood) take the arguments shown below, followed by ApiOptions. [Tests](../client/tests/openapi_tests.blood) exercise each method against a local server. Done covers HTTP routing and transport, including the raw response. Apify enforces the request schema and permissions. No live calls are part of this test.

| HTTP | Path | Status | ApifyClient method | JS counterpart | Python counterpart |
|---|---|---|---|---|---|
| GET | `/v2/actors` | done | `actors_get()` | `actor_collection.list` | `actor_collection.list` |
| POST | `/v2/actors` | done | `actors_post()` | `actor_collection.create` | `actor_collection.create` |
| GET | `/v2/actors/{actorId}` | done | `actor_get(actor_id)` | `actor.get` | `actor.get` |
| PUT | `/v2/actors/{actorId}` | done | `actor_put(actor_id)` | `actor.update` | `actor.update` |
| DELETE | `/v2/actors/{actorId}` | done | `actor_delete(actor_id)` | `actor.delete` | `actor.delete` |
| GET | `/v2/actors/{actorId}/versions` | done | `actor_versions_get(actor_id)` | `actor_version_collection.list` | `actor_version_collection.list` |
| POST | `/v2/actors/{actorId}/versions` | done | `actor_versions_post(actor_id)` | `actor_version_collection.create` | `actor_version_collection.create` |
| GET | `/v2/actors/{actorId}/versions/{versionNumber}` | done | `actor_version_get(actor_id, version_number)` | `actor_version.get` | `actor_version.get` |
| PUT | `/v2/actors/{actorId}/versions/{versionNumber}` | done | `actor_version_put(actor_id, version_number)` | `actor_version.update` | `actor_version.update` |
| POST | `/v2/actors/{actorId}/versions/{versionNumber}` | done | `actor_version_post(actor_id, version_number)` | `actor_version.update` | `actor_version.update` |
| DELETE | `/v2/actors/{actorId}/versions/{versionNumber}` | done | `actor_version_delete(actor_id, version_number)` | `actor_version.delete` | `actor_version.delete` |
| PUT | `/v2/actors/{actorId}/versions/{versionNumber}/build-on-push` | done | `actor_version_build_on_push_put(actor_id, version_number)` |  |  |
| GET | `/v2/actors/{actorId}/versions/{versionNumber}/env-vars` | done | `actor_version_env_vars_get(actor_id, version_number)` | `actor_env_var_collection.list` | `actor_env_var_collection.list` |
| POST | `/v2/actors/{actorId}/versions/{versionNumber}/env-vars` | done | `actor_version_env_vars_post(actor_id, version_number)` | `actor_env_var_collection.create` | `actor_env_var_collection.create` |
| GET | `/v2/actors/{actorId}/versions/{versionNumber}/env-vars/{envVarName}` | done | `actor_version_env_var_get(actor_id, version_number, env_var_name)` | `actor_env_var.get` | `actor_env_var.get` |
| PUT | `/v2/actors/{actorId}/versions/{versionNumber}/env-vars/{envVarName}` | done | `actor_version_env_var_put(actor_id, version_number, env_var_name)` | `actor_env_var.update` | `actor_env_var.update` |
| POST | `/v2/actors/{actorId}/versions/{versionNumber}/env-vars/{envVarName}` | done | `actor_version_env_var_post(actor_id, version_number, env_var_name)` | `actor_env_var.update` | `actor_env_var.update` |
| DELETE | `/v2/actors/{actorId}/versions/{versionNumber}/env-vars/{envVarName}` | done | `actor_version_env_var_delete(actor_id, version_number, env_var_name)` | `actor_env_var.delete` | `actor_env_var.delete` |
| GET | `/v2/actors/{actorId}/webhooks` | done | `actor_webhooks_get(actor_id)` | `webhook_collection.list` | `webhook_collection.list` |
| GET | `/v2/actors/{actorId}/oauth-connections` | done | `actor_oauth_connections_get(actor_id)` |  |  |
| GET | `/v2/actors/{actorId}/builds` | done | `actors_builds_get(actor_id)` | `build_collection.list` | `build_collection.list` |
| POST | `/v2/actors/{actorId}/builds` | done | `actors_builds_post(actor_id, version)` | `actor.build` | `actor.build` |
| GET | `/v2/actors/{actorId}/builds/default` | done | `actor_build_default_get(actor_id)` | `actor.defaultBuild` | `actor.default_build` |
| GET | `/v2/actors/{actorId}/builds/{buildId}/openapi.json` | done | `actor_openapi_json_get(actor_id, build_id)` | `build.getOpenApiDefinition` | `build.get_open_api_definition` |
| GET | `/v2/actors/{actorId}/builds/{buildId}` | done | `actors_build_get(actor_id, build_id)` | `build.get` | `build.get` |
| POST | `/v2/actors/{actorId}/builds/{buildId}/abort` | done | `actors_build_abort_post(actor_id, build_id)` | `build.abort` | `build.abort` |
| GET | `/v2/actors/{actorId}/runs` | done | `actors_runs_get(actor_id)` | `run_collection.list` | `run_collection.list` |
| POST | `/v2/actors/{actorId}/runs` | done | `actors_runs_post(actor_id)` | `actor.start` | `actor.start` |
| POST | `/v2/actors/{actorId}/run-sync` | done | `actor_run_sync_post(actor_id)` |  |  |
| GET | `/v2/actors/{actorId}/run-sync` | done | `actor_run_sync_get(actor_id)` |  |  |
| POST | `/v2/actors/{actorId}/run-sync-get-dataset-items` | done | `actor_run_sync_get_dataset_items_post(actor_id)` |  |  |
| GET | `/v2/actors/{actorId}/run-sync-get-dataset-items` | done | `actor_run_sync_get_dataset_items_get(actor_id)` |  |  |
| POST | `/v2/actors/{actorId}/validate-input` | done | `actor_validate_input_post(actor_id)` | `actor.validateInput` | `actor.validate_input` |
| POST | `/v2/actors/{actorId}/runs/{runId}/resurrect` | done | `actor_run_resurrect_post(actor_id, run_id)` | `run.resurrect` | `run.resurrect` |
| GET | `/v2/actors/{actorId}/runs/last` | done | `actor_runs_last_get(actor_id)` | `run.get` | `run.get` |
| GET | `/v2/actors/{actorId}/runs/last/dataset` | done | `actor_runs_last_dataset_get(actor_id)` | `dataset.get` | `dataset.get` |
| PUT | `/v2/actors/{actorId}/runs/last/dataset` | done | `actor_runs_last_dataset_put(actor_id)` | `dataset.update` | `dataset.update` |
| DELETE | `/v2/actors/{actorId}/runs/last/dataset` | done | `actor_runs_last_dataset_delete(actor_id)` | `dataset.delete` | `dataset.delete` |
| GET | `/v2/actors/{actorId}/runs/last/dataset/items` | done | `actor_runs_last_dataset_items_get(actor_id)` | `dataset.listItems` | `dataset.list_items` |
| POST | `/v2/actors/{actorId}/runs/last/dataset/items` | done | `actor_runs_last_dataset_items_post(actor_id)` | `dataset.pushItems` | `dataset.push_items` |
| GET | `/v2/actors/{actorId}/runs/last/dataset/statistics` | done | `actor_runs_last_dataset_statistics_get(actor_id)` | `dataset.getStatistics` | `dataset.get_statistics` |
| GET | `/v2/actors/{actorId}/runs/last/key-value-store` | done | `actor_runs_last_key_value_store_get(actor_id)` | `key_value_store.get` | `key_value_store.get` |
| PUT | `/v2/actors/{actorId}/runs/last/key-value-store` | done | `actor_runs_last_key_value_store_put(actor_id)` | `key_value_store.update` | `key_value_store.update` |
| DELETE | `/v2/actors/{actorId}/runs/last/key-value-store` | done | `actor_runs_last_key_value_store_delete(actor_id)` | `key_value_store.delete` | `key_value_store.delete` |
| GET | `/v2/actors/{actorId}/runs/last/key-value-store/keys` | done | `actor_runs_last_key_value_store_keys_get(actor_id)` | `key_value_store.listKeys` | `key_value_store.list_keys` |
| GET | `/v2/actors/{actorId}/runs/last/key-value-store/records` | done | `actor_runs_last_key_value_store_records_get(actor_id)` |  |  |
| GET | `/v2/actors/{actorId}/runs/last/key-value-store/records/{recordKey}` | done | `actor_runs_last_key_value_store_record_get(actor_id, record_key)` | `key_value_store.getRecord` | `key_value_store.get_record` |
| PUT | `/v2/actors/{actorId}/runs/last/key-value-store/records/{recordKey}` | done | `actor_runs_last_key_value_store_record_put(actor_id, record_key)` | `key_value_store.setRecord` | `key_value_store.set_record` |
| POST | `/v2/actors/{actorId}/runs/last/key-value-store/records/{recordKey}` | done | `actor_runs_last_key_value_store_record_post(actor_id, record_key)` | `key_value_store.setRecord` | `key_value_store.set_record` |
| DELETE | `/v2/actors/{actorId}/runs/last/key-value-store/records/{recordKey}` | done | `actor_runs_last_key_value_store_record_delete(actor_id, record_key)` | `key_value_store.deleteRecord` | `key_value_store.delete_record` |
| GET | `/v2/actors/{actorId}/runs/last/request-queue` | done | `actor_runs_last_request_queue_get(actor_id)` | `request_queue.get` | `request_queue.get` |
| PUT | `/v2/actors/{actorId}/runs/last/request-queue` | done | `actor_runs_last_request_queue_put(actor_id)` | `request_queue.update` | `request_queue.update` |
| DELETE | `/v2/actors/{actorId}/runs/last/request-queue` | done | `actor_runs_last_request_queue_delete(actor_id)` | `request_queue.delete` | `request_queue.delete` |
| GET | `/v2/actors/{actorId}/runs/last/request-queue/requests` | done | `actor_runs_last_request_queue_requests_get(actor_id)` | `request_queue.listRequests` | `request_queue.list_requests` |
| POST | `/v2/actors/{actorId}/runs/last/request-queue/requests` | done | `actor_runs_last_request_queue_requests_post(actor_id)` | `request_queue.addRequest` | `request_queue.add_request` |
| POST | `/v2/actors/{actorId}/runs/last/request-queue/requests/batch` | done | `actor_runs_last_request_queue_requests_batch_post(actor_id)` | `request_queue.batchAddRequests` | `request_queue.batch_add_requests` |
| DELETE | `/v2/actors/{actorId}/runs/last/request-queue/requests/batch` | done | `actor_runs_last_request_queue_requests_batch_delete(actor_id)` | `request_queue.batchDeleteRequests` | `request_queue.batch_delete_requests` |
| POST | `/v2/actors/{actorId}/runs/last/request-queue/requests/unlock` | done | `actor_runs_last_request_queue_requests_unlock_post(actor_id)` | `request_queue.unlockRequests` | `request_queue.unlock_requests` |
| GET | `/v2/actors/{actorId}/runs/last/request-queue/requests/{requestId}` | done | `actor_runs_last_request_queue_request_get(actor_id, request_id)` | `request_queue.getRequest` | `request_queue.get_request` |
| PUT | `/v2/actors/{actorId}/runs/last/request-queue/requests/{requestId}` | done | `actor_runs_last_request_queue_request_put(actor_id, request_id)` | `request_queue.updateRequest` | `request_queue.update_request` |
| DELETE | `/v2/actors/{actorId}/runs/last/request-queue/requests/{requestId}` | done | `actor_runs_last_request_queue_request_delete(actor_id, request_id)` | `request_queue.deleteRequest` | `request_queue.delete_request` |
| PUT | `/v2/actors/{actorId}/runs/last/request-queue/requests/{requestId}/lock` | done | `actor_runs_last_request_queue_request_lock_put(actor_id, request_id, lock_secs)` | `request_queue.prolongRequestLock` | `request_queue.prolong_request_lock` |
| DELETE | `/v2/actors/{actorId}/runs/last/request-queue/requests/{requestId}/lock` | done | `actor_runs_last_request_queue_request_lock_delete(actor_id, request_id)` | `request_queue.deleteRequestLock` | `request_queue.delete_request_lock` |
| GET | `/v2/actors/{actorId}/runs/last/request-queue/head` | done | `actor_runs_last_request_queue_head_get(actor_id)` | `request_queue.listHead` | `request_queue.list_head` |
| POST | `/v2/actors/{actorId}/runs/last/request-queue/head/lock` | done | `actor_runs_last_request_queue_head_lock_post(actor_id, lock_secs)` | `request_queue.listAndLockHead` | `request_queue.list_and_lock_head` |
| GET | `/v2/actors/{actorId}/runs/last/log` | done | `actor_runs_last_log_get(actor_id)` | `log.get` | `log.get` |
| POST | `/v2/actors/{actorId}/runs/last/abort` | done | `actor_runs_last_abort_post(actor_id)` | `run.abort` | `run.abort` |
| POST | `/v2/actors/{actorId}/runs/last/metamorph` | done | `actor_runs_last_metamorph_post(actor_id, target_actor_id)` | `run.metamorph` | `run.metamorph` |
| POST | `/v2/actors/{actorId}/runs/last/reboot` | done | `actor_runs_last_reboot_post(actor_id)` | `run.reboot` | `run.reboot` |
| GET | `/v2/actors/{actorId}/runs/{runId}` | done | `actors_run_get(actor_id, run_id)` | `run.get` | `run.get` |
| POST | `/v2/actors/{actorId}/runs/{runId}/abort` | done | `actors_run_abort_post(actor_id, run_id)` | `run.abort` | `run.abort` |
| POST | `/v2/actors/{actorId}/runs/{runId}/metamorph` | done | `actors_run_metamorph_post(actor_id, run_id, target_actor_id)` | `run.metamorph` | `run.metamorph` |
| GET | `/v2/actor-tasks` | done | `actor_tasks_get()` | `task_collection.list` | `task_collection.list` |
| POST | `/v2/actor-tasks` | done | `actor_tasks_post()` | `task_collection.create` | `task_collection.create` |
| GET | `/v2/actor-tasks/{actorTaskId}` | done | `actor_task_get(actor_task_id)` | `task.get` | `task.get` |
| PUT | `/v2/actor-tasks/{actorTaskId}` | done | `actor_task_put(actor_task_id)` | `task.update` | `task.update` |
| DELETE | `/v2/actor-tasks/{actorTaskId}` | done | `actor_task_delete(actor_task_id)` | `task.delete` | `task.delete` |
| GET | `/v2/actor-tasks/{actorTaskId}/input` | done | `actor_task_input_get(actor_task_id)` | `task.getInput` | `task.get_input` |
| PUT | `/v2/actor-tasks/{actorTaskId}/input` | done | `actor_task_input_put(actor_task_id)` | `task.updateInput` | `task.update_input` |
| GET | `/v2/actor-tasks/{actorTaskId}/webhooks` | done | `actor_task_webhooks_get(actor_task_id)` | `webhook_collection.list` | `webhook_collection.list` |
| GET | `/v2/actor-tasks/{actorTaskId}/runs` | done | `actor_task_runs_get(actor_task_id)` | `run_collection.list` | `run_collection.list` |
| POST | `/v2/actor-tasks/{actorTaskId}/runs` | done | `actor_task_runs_post(actor_task_id)` | `task.start` | `task.start` |
| GET | `/v2/actor-tasks/{actorTaskId}/run-sync` | done | `actor_task_run_sync_get(actor_task_id)` |  |  |
| POST | `/v2/actor-tasks/{actorTaskId}/run-sync` | done | `actor_task_run_sync_post(actor_task_id)` |  |  |
| GET | `/v2/actor-tasks/{actorTaskId}/run-sync-get-dataset-items` | done | `actor_task_run_sync_get_dataset_items_get(actor_task_id)` |  |  |
| POST | `/v2/actor-tasks/{actorTaskId}/run-sync-get-dataset-items` | done | `actor_task_run_sync_get_dataset_items_post(actor_task_id)` |  |  |
| GET | `/v2/actor-tasks/{actorTaskId}/runs/last` | done | `actor_task_runs_last_get(actor_task_id)` | `run.get` | `run.get` |
| GET | `/v2/actor-tasks/{actorTaskId}/runs/last/log` | done | `actor_task_last_log_get(actor_task_id)` | `log.get` | `log.get` |
| POST | `/v2/actor-tasks/{actorTaskId}/runs/last/abort` | done | `actor_task_runs_last_abort_post(actor_task_id)` | `run.abort` | `run.abort` |
| POST | `/v2/actor-tasks/{actorTaskId}/runs/last/metamorph` | done | `actor_task_runs_last_metamorph_post(actor_task_id, target_actor_id)` | `run.metamorph` | `run.metamorph` |
| POST | `/v2/actor-tasks/{actorTaskId}/runs/last/reboot` | done | `actor_task_runs_last_reboot_post(actor_task_id)` | `run.reboot` | `run.reboot` |
| GET | `/v2/actor-tasks/{actorTaskId}/runs/last/dataset` | done | `actor_task_runs_last_dataset_get(actor_task_id)` | `dataset.get` | `dataset.get` |
| PUT | `/v2/actor-tasks/{actorTaskId}/runs/last/dataset` | done | `actor_task_runs_last_dataset_put(actor_task_id)` | `dataset.update` | `dataset.update` |
| DELETE | `/v2/actor-tasks/{actorTaskId}/runs/last/dataset` | done | `actor_task_runs_last_dataset_delete(actor_task_id)` | `dataset.delete` | `dataset.delete` |
| GET | `/v2/actor-tasks/{actorTaskId}/runs/last/dataset/items` | done | `actor_task_runs_last_dataset_items_get(actor_task_id)` | `dataset.listItems` | `dataset.list_items` |
| POST | `/v2/actor-tasks/{actorTaskId}/runs/last/dataset/items` | done | `actor_task_runs_last_dataset_items_post(actor_task_id)` | `dataset.pushItems` | `dataset.push_items` |
| GET | `/v2/actor-tasks/{actorTaskId}/runs/last/dataset/statistics` | done | `actor_task_runs_last_dataset_statistics_get(actor_task_id)` | `dataset.getStatistics` | `dataset.get_statistics` |
| GET | `/v2/actor-tasks/{actorTaskId}/runs/last/key-value-store` | done | `actor_task_runs_last_key_value_store_get(actor_task_id)` | `key_value_store.get` | `key_value_store.get` |
| PUT | `/v2/actor-tasks/{actorTaskId}/runs/last/key-value-store` | done | `actor_task_runs_last_key_value_store_put(actor_task_id)` | `key_value_store.update` | `key_value_store.update` |
| DELETE | `/v2/actor-tasks/{actorTaskId}/runs/last/key-value-store` | done | `actor_task_runs_last_key_value_store_delete(actor_task_id)` | `key_value_store.delete` | `key_value_store.delete` |
| GET | `/v2/actor-tasks/{actorTaskId}/runs/last/key-value-store/keys` | done | `actor_task_runs_last_key_value_store_keys_get(actor_task_id)` | `key_value_store.listKeys` | `key_value_store.list_keys` |
| GET | `/v2/actor-tasks/{actorTaskId}/runs/last/key-value-store/records` | done | `actor_task_runs_last_key_value_store_records_get(actor_task_id)` |  |  |
| GET | `/v2/actor-tasks/{actorTaskId}/runs/last/key-value-store/records/{recordKey}` | done | `actor_task_runs_last_key_value_store_record_get(actor_task_id, record_key)` | `key_value_store.getRecord` | `key_value_store.get_record` |
| PUT | `/v2/actor-tasks/{actorTaskId}/runs/last/key-value-store/records/{recordKey}` | done | `actor_task_runs_last_key_value_store_record_put(actor_task_id, record_key)` | `key_value_store.setRecord` | `key_value_store.set_record` |
| POST | `/v2/actor-tasks/{actorTaskId}/runs/last/key-value-store/records/{recordKey}` | done | `actor_task_runs_last_key_value_store_record_post(actor_task_id, record_key)` | `key_value_store.setRecord` | `key_value_store.set_record` |
| DELETE | `/v2/actor-tasks/{actorTaskId}/runs/last/key-value-store/records/{recordKey}` | done | `actor_task_runs_last_key_value_store_record_delete(actor_task_id, record_key)` | `key_value_store.deleteRecord` | `key_value_store.delete_record` |
| GET | `/v2/actor-tasks/{actorTaskId}/runs/last/request-queue` | done | `actor_task_runs_last_request_queue_get(actor_task_id)` | `request_queue.get` | `request_queue.get` |
| PUT | `/v2/actor-tasks/{actorTaskId}/runs/last/request-queue` | done | `actor_task_runs_last_request_queue_put(actor_task_id)` | `request_queue.update` | `request_queue.update` |
| DELETE | `/v2/actor-tasks/{actorTaskId}/runs/last/request-queue` | done | `actor_task_runs_last_request_queue_delete(actor_task_id)` | `request_queue.delete` | `request_queue.delete` |
| GET | `/v2/actor-tasks/{actorTaskId}/runs/last/request-queue/head` | done | `actor_task_runs_last_request_queue_head_get(actor_task_id)` | `request_queue.listHead` | `request_queue.list_head` |
| POST | `/v2/actor-tasks/{actorTaskId}/runs/last/request-queue/head/lock` | done | `actor_task_runs_last_request_queue_head_lock_post(actor_task_id, lock_secs)` | `request_queue.listAndLockHead` | `request_queue.list_and_lock_head` |
| GET | `/v2/actor-tasks/{actorTaskId}/runs/last/request-queue/requests` | done | `actor_task_runs_last_request_queue_requests_get(actor_task_id)` | `request_queue.listRequests` | `request_queue.list_requests` |
| POST | `/v2/actor-tasks/{actorTaskId}/runs/last/request-queue/requests` | done | `actor_task_runs_last_request_queue_requests_post(actor_task_id)` | `request_queue.addRequest` | `request_queue.add_request` |
| POST | `/v2/actor-tasks/{actorTaskId}/runs/last/request-queue/requests/batch` | done | `actor_task_runs_last_request_queue_requests_batch_post(actor_task_id)` | `request_queue.batchAddRequests` | `request_queue.batch_add_requests` |
| DELETE | `/v2/actor-tasks/{actorTaskId}/runs/last/request-queue/requests/batch` | done | `actor_task_runs_last_request_queue_requests_batch_delete(actor_task_id)` | `request_queue.batchDeleteRequests` | `request_queue.batch_delete_requests` |
| POST | `/v2/actor-tasks/{actorTaskId}/runs/last/request-queue/requests/unlock` | done | `actor_task_runs_last_request_queue_requests_unlock_post(actor_task_id)` | `request_queue.unlockRequests` | `request_queue.unlock_requests` |
| GET | `/v2/actor-tasks/{actorTaskId}/runs/last/request-queue/requests/{requestId}` | done | `actor_task_runs_last_request_queue_request_get(actor_task_id, request_id)` | `request_queue.getRequest` | `request_queue.get_request` |
| PUT | `/v2/actor-tasks/{actorTaskId}/runs/last/request-queue/requests/{requestId}` | done | `actor_task_runs_last_request_queue_request_put(actor_task_id, request_id)` | `request_queue.updateRequest` | `request_queue.update_request` |
| DELETE | `/v2/actor-tasks/{actorTaskId}/runs/last/request-queue/requests/{requestId}` | done | `actor_task_runs_last_request_queue_request_delete(actor_task_id, request_id)` | `request_queue.deleteRequest` | `request_queue.delete_request` |
| PUT | `/v2/actor-tasks/{actorTaskId}/runs/last/request-queue/requests/{requestId}/lock` | done | `actor_task_runs_last_request_queue_request_lock_put(actor_task_id, request_id, lock_secs)` | `request_queue.prolongRequestLock` | `request_queue.prolong_request_lock` |
| DELETE | `/v2/actor-tasks/{actorTaskId}/runs/last/request-queue/requests/{requestId}/lock` | done | `actor_task_runs_last_request_queue_request_lock_delete(actor_task_id, request_id)` | `request_queue.deleteRequestLock` | `request_queue.delete_request_lock` |
| GET | `/v2/actor-runs` | done | `actor_runs_get()` | `run_collection.list` | `run_collection.list` |
| GET | `/v2/actor-runs/{runId}` | done | `actor_run_get(run_id)` | `run.get` | `run.get` |
| PUT | `/v2/actor-runs/{runId}` | done | `actor_run_put(run_id)` | `run.update` | `run.update` |
| DELETE | `/v2/actor-runs/{runId}` | done | `actor_run_delete(run_id)` | `run.delete` | `run.delete` |
| POST | `/v2/actor-runs/{runId}/abort` | done | `actor_run_abort_post(run_id)` | `run.abort` | `run.abort` |
| POST | `/v2/actor-runs/{runId}/metamorph` | done | `actor_run_metamorph_post(run_id, target_actor_id)` | `run.metamorph` | `run.metamorph` |
| POST | `/v2/actor-runs/{runId}/reboot` | done | `actor_run_reboot_post(run_id)` | `run.reboot` | `run.reboot` |
| POST | `/v2/actor-runs/{runId}/resurrect` | done | `post_resurrect_run(run_id)` | `run.resurrect` | `run.resurrect` |
| POST | `/v2/actor-runs/{runId}/charge` | done | `post_charge_run(run_id, idempotency_key)` | `run.charge` | `run.charge` |
| GET | `/v2/actor-runs/{runId}/dataset` | done | `actor_run_dataset_get(run_id)` | `dataset.get` | `dataset.get` |
| PUT | `/v2/actor-runs/{runId}/dataset` | done | `actor_run_dataset_put(run_id)` | `dataset.update` | `dataset.update` |
| DELETE | `/v2/actor-runs/{runId}/dataset` | done | `actor_run_dataset_delete(run_id)` | `dataset.delete` | `dataset.delete` |
| GET | `/v2/actor-runs/{runId}/dataset/items` | done | `actor_run_dataset_items_get(run_id)` | `dataset.listItems` | `dataset.list_items` |
| POST | `/v2/actor-runs/{runId}/dataset/items` | done | `actor_run_dataset_items_post(run_id)` | `dataset.pushItems` | `dataset.push_items` |
| GET | `/v2/actor-runs/{runId}/dataset/statistics` | done | `actor_run_dataset_statistics_get(run_id)` | `dataset.getStatistics` | `dataset.get_statistics` |
| GET | `/v2/actor-runs/{runId}/key-value-store` | done | `actor_run_key_value_store_get(run_id)` | `key_value_store.get` | `key_value_store.get` |
| PUT | `/v2/actor-runs/{runId}/key-value-store` | done | `actor_run_key_value_store_put(run_id)` | `key_value_store.update` | `key_value_store.update` |
| DELETE | `/v2/actor-runs/{runId}/key-value-store` | done | `actor_run_key_value_store_delete(run_id)` | `key_value_store.delete` | `key_value_store.delete` |
| GET | `/v2/actor-runs/{runId}/key-value-store/keys` | done | `actor_run_key_value_store_keys_get(run_id)` | `key_value_store.listKeys` | `key_value_store.list_keys` |
| GET | `/v2/actor-runs/{runId}/key-value-store/records` | done | `actor_run_key_value_store_records_get(run_id)` |  |  |
| GET | `/v2/actor-runs/{runId}/key-value-store/records/{recordKey}` | done | `actor_run_key_value_store_record_get(run_id, record_key)` | `key_value_store.getRecord` | `key_value_store.get_record` |
| PUT | `/v2/actor-runs/{runId}/key-value-store/records/{recordKey}` | done | `actor_run_key_value_store_record_put(run_id, record_key)` | `key_value_store.setRecord` | `key_value_store.set_record` |
| POST | `/v2/actor-runs/{runId}/key-value-store/records/{recordKey}` | done | `actor_run_key_value_store_record_post(run_id, record_key)` | `key_value_store.setRecord` | `key_value_store.set_record` |
| DELETE | `/v2/actor-runs/{runId}/key-value-store/records/{recordKey}` | done | `actor_run_key_value_store_record_delete(run_id, record_key)` | `key_value_store.deleteRecord` | `key_value_store.delete_record` |
| GET | `/v2/actor-runs/{runId}/request-queue` | done | `actor_run_request_queue_get(run_id)` | `request_queue.get` | `request_queue.get` |
| PUT | `/v2/actor-runs/{runId}/request-queue` | done | `actor_run_request_queue_put(run_id)` | `request_queue.update` | `request_queue.update` |
| DELETE | `/v2/actor-runs/{runId}/request-queue` | done | `actor_run_request_queue_delete(run_id)` | `request_queue.delete` | `request_queue.delete` |
| GET | `/v2/actor-runs/{runId}/request-queue/requests` | done | `actor_run_request_queue_requests_get(run_id)` | `request_queue.listRequests` | `request_queue.list_requests` |
| POST | `/v2/actor-runs/{runId}/request-queue/requests` | done | `actor_run_request_queue_requests_post(run_id)` | `request_queue.addRequest` | `request_queue.add_request` |
| POST | `/v2/actor-runs/{runId}/request-queue/requests/batch` | done | `actor_run_request_queue_requests_batch_post(run_id)` | `request_queue.batchAddRequests` | `request_queue.batch_add_requests` |
| DELETE | `/v2/actor-runs/{runId}/request-queue/requests/batch` | done | `actor_run_request_queue_requests_batch_delete(run_id)` | `request_queue.batchDeleteRequests` | `request_queue.batch_delete_requests` |
| POST | `/v2/actor-runs/{runId}/request-queue/requests/unlock` | done | `actor_run_request_queue_requests_unlock_post(run_id)` | `request_queue.unlockRequests` | `request_queue.unlock_requests` |
| GET | `/v2/actor-runs/{runId}/request-queue/requests/{requestId}` | done | `actor_run_request_queue_request_get(run_id, request_id)` | `request_queue.getRequest` | `request_queue.get_request` |
| PUT | `/v2/actor-runs/{runId}/request-queue/requests/{requestId}` | done | `actor_run_request_queue_request_put(run_id, request_id)` | `request_queue.updateRequest` | `request_queue.update_request` |
| DELETE | `/v2/actor-runs/{runId}/request-queue/requests/{requestId}` | done | `actor_run_request_queue_request_delete(run_id, request_id)` | `request_queue.deleteRequest` | `request_queue.delete_request` |
| PUT | `/v2/actor-runs/{runId}/request-queue/requests/{requestId}/lock` | done | `actor_run_request_queue_request_lock_put(run_id, request_id, lock_secs)` | `request_queue.prolongRequestLock` | `request_queue.prolong_request_lock` |
| DELETE | `/v2/actor-runs/{runId}/request-queue/requests/{requestId}/lock` | done | `actor_run_request_queue_request_lock_delete(run_id, request_id)` | `request_queue.deleteRequestLock` | `request_queue.delete_request_lock` |
| GET | `/v2/actor-runs/{runId}/request-queue/head` | done | `actor_run_request_queue_head_get(run_id)` | `request_queue.listHead` | `request_queue.list_head` |
| POST | `/v2/actor-runs/{runId}/request-queue/head/lock` | done | `actor_run_request_queue_head_lock_post(run_id, lock_secs)` | `request_queue.listAndLockHead` | `request_queue.list_and_lock_head` |
| GET | `/v2/actor-runs/{runId}/log` | done | `actor_run_log_get(run_id)` | `log.get` | `log.get` |
| GET | `/v2/actor-builds` | done | `actor_builds_get()` | `build_collection.list` | `build_collection.list` |
| GET | `/v2/actor-builds/{buildId}` | done | `actor_build_get(build_id)` | `build.get` | `build.get` |
| DELETE | `/v2/actor-builds/{buildId}` | done | `actor_build_delete(build_id)` | `build.delete` | `build.delete` |
| POST | `/v2/actor-builds/{buildId}/abort` | done | `actor_build_abort_post(build_id)` | `build.abort` | `build.abort` |
| GET | `/v2/actor-builds/{buildId}/log` | done | `actor_build_log_get(build_id)` | `log.get` | `log.get` |
| GET | `/v2/actor-builds/{buildId}/openapi.json` | done | `actor_build_openapi_json_get(build_id)` | `build.getOpenApiDefinition` | `build.get_open_api_definition` |
| GET | `/v2/actor-oauth-accounts/{connectionId}/accounts` | done | `actor_o_auth_accounts_get(connection_id)` |  |  |
| GET | `/v2/actor-oauth-accounts/{accountId}` | done | `actor_o_auth_account_get(account_id)` |  |  |
| GET | `/v2/key-value-stores` | done | `key_value_stores_get()` | `key_value_store_collection.list` | `key_value_store_collection.list` |
| POST | `/v2/key-value-stores` | done | `key_value_stores_post()` | `key_value_store_collection.getOrCreate` | `key_value_store_collection.get_or_create` |
| GET | `/v2/key-value-stores/{storeId}` | done | `key_value_store_get(store_id)` | `key_value_store.get` | `key_value_store.get` |
| PUT | `/v2/key-value-stores/{storeId}` | done | `key_value_store_put(store_id)` | `key_value_store.update` | `key_value_store.update` |
| DELETE | `/v2/key-value-stores/{storeId}` | done | `key_value_store_delete(store_id)` | `key_value_store.delete` | `key_value_store.delete` |
| GET | `/v2/key-value-stores/{storeId}/keys` | done | `key_value_store_keys_get(store_id)` | `key_value_store.listKeys` | `key_value_store.list_keys` |
| GET | `/v2/key-value-stores/{storeId}/records` | done | `key_value_store_records_get(store_id)` |  |  |
| GET | `/v2/key-value-stores/{storeId}/records/{recordKey}` | done | `key_value_store_record_get(store_id, record_key)` | `key_value_store.getRecord` | `key_value_store.get_record` |
| HEAD | `/v2/key-value-stores/{storeId}/records/{recordKey}` | done | `key_value_store_record_head(store_id, record_key)` | `key_value_store.recordExists` | `key_value_store.record_exists` |
| PUT | `/v2/key-value-stores/{storeId}/records/{recordKey}` | done | `key_value_store_record_put(store_id, record_key)` | `key_value_store.setRecord` | `key_value_store.set_record` |
| POST | `/v2/key-value-stores/{storeId}/records/{recordKey}` | done | `key_value_store_record_post(store_id, record_key)` | `key_value_store.setRecord` | `key_value_store.set_record` |
| DELETE | `/v2/key-value-stores/{storeId}/records/{recordKey}` | done | `key_value_store_record_delete(store_id, record_key)` | `key_value_store.deleteRecord` | `key_value_store.delete_record` |
| GET | `/v2/datasets` | done | `datasets_get()` | `dataset_collection.list` | `dataset_collection.list` |
| POST | `/v2/datasets` | done | `datasets_post()` | `dataset_collection.getOrCreate` | `dataset_collection.get_or_create` |
| GET | `/v2/datasets/{datasetId}` | done | `dataset_get(dataset_id)` | `dataset.get` | `dataset.get` |
| PUT | `/v2/datasets/{datasetId}` | done | `dataset_put(dataset_id)` | `dataset.update` | `dataset.update` |
| DELETE | `/v2/datasets/{datasetId}` | done | `dataset_delete(dataset_id)` | `dataset.delete` | `dataset.delete` |
| GET | `/v2/datasets/{datasetId}/items` | done | `dataset_items_get(dataset_id)` | `dataset.listItems` | `dataset.list_items` |
| HEAD | `/v2/datasets/{datasetId}/items` | done | `dataset_items_head(dataset_id)` |  |  |
| POST | `/v2/datasets/{datasetId}/items` | done | `dataset_items_post(dataset_id)` | `dataset.pushItems` | `dataset.push_items` |
| GET | `/v2/datasets/{datasetId}/statistics` | done | `dataset_statistics_get(dataset_id)` | `dataset.getStatistics` | `dataset.get_statistics` |
| GET | `/v2/request-queues` | done | `request_queues_get()` | `request_queue_collection.list` | `request_queue_collection.list` |
| POST | `/v2/request-queues` | done | `request_queues_post()` | `request_queue_collection.getOrCreate` | `request_queue_collection.get_or_create` |
| GET | `/v2/request-queues/{queueId}` | done | `request_queue_get(queue_id)` | `request_queue.get` | `request_queue.get` |
| PUT | `/v2/request-queues/{queueId}` | done | `request_queue_put(queue_id)` | `request_queue.update` | `request_queue.update` |
| DELETE | `/v2/request-queues/{queueId}` | done | `request_queue_delete(queue_id)` | `request_queue.delete` | `request_queue.delete` |
| POST | `/v2/request-queues/{queueId}/requests/batch` | done | `request_queue_requests_batch_post(queue_id)` | `request_queue.batchAddRequests` | `request_queue.batch_add_requests` |
| DELETE | `/v2/request-queues/{queueId}/requests/batch` | done | `request_queue_requests_batch_delete(queue_id)` | `request_queue.batchDeleteRequests` | `request_queue.batch_delete_requests` |
| POST | `/v2/request-queues/{queueId}/requests/unlock` | done | `request_queue_requests_unlock_post(queue_id)` | `request_queue.unlockRequests` | `request_queue.unlock_requests` |
| GET | `/v2/request-queues/{queueId}/requests` | done | `request_queue_requests_get(queue_id)` | `request_queue.listRequests` | `request_queue.list_requests` |
| POST | `/v2/request-queues/{queueId}/requests` | done | `request_queue_requests_post(queue_id)` | `request_queue.addRequest` | `request_queue.add_request` |
| GET | `/v2/request-queues/{queueId}/requests/{requestId}` | done | `request_queue_request_get(queue_id, request_id)` | `request_queue.getRequest` | `request_queue.get_request` |
| PUT | `/v2/request-queues/{queueId}/requests/{requestId}` | done | `request_queue_request_put(queue_id, request_id)` | `request_queue.updateRequest` | `request_queue.update_request` |
| DELETE | `/v2/request-queues/{queueId}/requests/{requestId}` | done | `request_queue_request_delete(queue_id, request_id)` | `request_queue.deleteRequest` | `request_queue.delete_request` |
| GET | `/v2/request-queues/{queueId}/head` | done | `request_queue_head_get(queue_id)` | `request_queue.listHead` | `request_queue.list_head` |
| POST | `/v2/request-queues/{queueId}/head/lock` | done | `request_queue_head_lock_post(queue_id, lock_secs)` | `request_queue.listAndLockHead` | `request_queue.list_and_lock_head` |
| PUT | `/v2/request-queues/{queueId}/requests/{requestId}/lock` | done | `request_queue_request_lock_put(queue_id, request_id, lock_secs)` | `request_queue.prolongRequestLock` | `request_queue.prolong_request_lock` |
| DELETE | `/v2/request-queues/{queueId}/requests/{requestId}/lock` | done | `request_queue_request_lock_delete(queue_id, request_id)` | `request_queue.deleteRequestLock` | `request_queue.delete_request_lock` |
| GET | `/v2/webhooks` | done | `webhooks_get()` | `webhook_collection.list` | `webhook_collection.list` |
| POST | `/v2/webhooks` | done | `webhooks_post()` | `webhook_collection.create` | `webhook_collection.create` |
| GET | `/v2/webhooks/{webhookId}` | done | `webhook_get(webhook_id)` | `webhook.get` | `webhook.get` |
| PUT | `/v2/webhooks/{webhookId}` | done | `webhook_put(webhook_id)` | `webhook.update` | `webhook.update` |
| DELETE | `/v2/webhooks/{webhookId}` | done | `webhook_delete(webhook_id)` | `webhook.delete` | `webhook.delete` |
| POST | `/v2/webhooks/{webhookId}/test` | done | `webhook_test_post(webhook_id)` | `webhook.test` | `webhook.test` |
| GET | `/v2/webhooks/{webhookId}/dispatches` | done | `webhook_webhook_dispatches_get(webhook_id)` | `webhook_dispatch_collection.list` | `webhook_dispatch_collection.list` |
| GET | `/v2/webhook-dispatches` | done | `webhook_dispatches_get()` | `webhook_dispatch_collection.list` | `webhook_dispatch_collection.list` |
| GET | `/v2/webhook-dispatches/{dispatchId}` | done | `webhook_dispatch_get(dispatch_id)` | `webhook_dispatch.get` | `webhook_dispatch.get` |
| GET | `/v2/schedules` | done | `schedules_get()` | `schedule_collection.list` | `schedule_collection.list` |
| POST | `/v2/schedules` | done | `schedules_post()` | `schedule_collection.create` | `schedule_collection.create` |
| GET | `/v2/schedules/{scheduleId}` | done | `schedule_get(schedule_id)` | `schedule.get` | `schedule.get` |
| PUT | `/v2/schedules/{scheduleId}` | done | `schedule_put(schedule_id)` | `schedule.update` | `schedule.update` |
| DELETE | `/v2/schedules/{scheduleId}` | done | `schedule_delete(schedule_id)` | `schedule.delete` | `schedule.delete` |
| POST | `/v2/schedules/{scheduleId}/invoke` | done | `schedule_invoke_post(schedule_id)` |  |  |
| GET | `/v2/schedules/{scheduleId}/log` | done | `schedule_log_get(schedule_id)` | `schedule.getLog` | `schedule.get_log` |
| GET | `/v2/store` | done | `store_get()` | `store_collection.list` | `store_collection.list` |
| GET | `/v2/logs/{buildOrRunId}` | done | `log_get(build_or_run_id)` | `log.get` | `log.get` |
| GET | `/v2/users/{userId}` | done | `user_get(user_id)` | `user.get` | `user.get` |
| GET | `/v2/users/me` | done | `users_me_get()` | `user.get` | `user.get` |
| GET | `/v2/users/me/usage/monthly` | done | `users_me_usage_monthly_get()` | `user.monthlyUsage` | `user.monthly_usage` |
| GET | `/v2/users/me/limits` | done | `users_me_limits_get()` | `user.limits` | `user.limits` |
| PUT | `/v2/users/me/limits` | done | `users_me_limits_put()` | `user.updateLimits` | `user.update_limits` |
| GET | `/v2/users/me/identity` | done | `users_me_identity_get()` |  |  |
| GET | `/v2/users/{userId}/usage/monthly` | done | `users_usage_monthly_get(user_id)` | `user.monthlyUsage` | `user.monthly_usage` |
| GET | `/v2/users/{userId}/limits` | done | `users_limits_get(user_id)` | `user.limits` | `user.limits` |
| PUT | `/v2/users/{userId}/limits` | done | `users_limits_put(user_id)` | `user.updateLimits` | `user.update_limits` |
| GET | `/v2/integrations/git` | done | `integrations_git_get()` |  |  |
| POST | `/v2/integrations/git/{providerId}/create-repo` | done | `integrations_git_create_repo_post(provider_id)` |  |  |
| POST | `/v2/integrations/git/{providerId}/register-deployment-key` | done | `integrations_git_register_deployment_key_post(provider_id)` |  |  |
| GET | `/v2/browser-info` | done | `tools_browser_info_get()` |  |  |
| POST | `/v2/browser-info` | done | `tools_browser_info_post()` |  |  |
| PUT | `/v2/browser-info` | done | `tools_browser_info_put()` |  |  |
| DELETE | `/v2/browser-info` | done | `tools_browser_info_delete()` |  |  |
| POST | `/v2/tools/encode-and-sign` | done | `tools_encode_and_sign_post()` |  |  |
| POST | `/v2/tools/decode-and-verify` | done | `tools_decode_and_verify_post()` |  |  |
