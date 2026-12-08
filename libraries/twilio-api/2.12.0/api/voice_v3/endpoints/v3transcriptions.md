# Twilio API definition for public-api voice 1.0.0 — V3Transcriptions

## GET /v3/Transcriptions/{transcriptionId}

operationId: `FetchTranscription`

Fetch metadata about a specific transcription

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `transcriptionId` | path | string | yes | The unique identifier of the transcription to fetch |

| Response | Description | Body |
|---|---|---|
| 200 | Success | `voice.v3.transcription.LongRunningOperationResponse` |
| 400 | Bad Request | object |
| 401 | Unauthorized | object |
| 403 | Forbidden | object |
| 404 | Not Found | object |
| 429 | Too Many Requests | object |
| 500 | Internal Server Error | object |

## GET /v3/Transcriptions

operationId: `ListV3Transcriptions`

Retrieves a paginated, filterable list of transcriptions for the account, sorted by creation date (newest first).

Returns the account's transcriptions, newest first. Filters combine with AND, and paging uses the opaque cursors in meta rather than page numbers: pass meta.nextToken to advance and meta.previousToken to go back. A token is only valid for the filter set that produced it, so changing sourceId or the date range means starting a new walk.
Items are the transcription resource itself. Create and fetch-by-id return the long running operation envelope instead, because creation is asynchronous.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `createdAfter` | query | string (date-time) |  | Only include transcriptions created at or after this time (inclusive) |
| `createdBefore` | query | string (date-time) |  | Only include transcriptions created strictly before this time (exclusive) |
| `languageCode` | query | string |  | Only include transcriptions whose resolved language matches this value exactly. The comparison is case sensitive, so use the stored form, for example en-US. |
| `sourceId` | query | string |  | Only include transcriptions for this source audio. Must be a Recording SID in lowercase hex; anything else is rejected with a 400. |
| `status` | query | string enum: PENDING, RUNNING, COMPLETED, FAILED |  | Only include transcriptions in this status |
| `pageSize` | query | integer |  | Number of results per page. This endpoint caps at 100, which is lower than the shared pagination component's ceiling and matches what the service enforces. |
| `pageToken` | query | string |  | Opaque cursor for retrieving the next or previous page of results |

| Response | Description | Body |
|---|---|---|
| 200 | A page of transcriptions matching the given filters | `voice.v3.transcription.TranscriptionList` |
| 400 | Bad Request | object |
| 401 | Unauthorized | object |
| 403 | Forbidden | object |
| 422 | Returned only when filtering by sourceId whose total historical item count exceeds the service's scan cap. This is a fixed data volume limit on that one source rather than a problem with the request, so narrowing the other filters or retrying will not help. Error code 17535. | object |
| 429 | Too Many Requests | object |
| 500 | Internal Server Error | object |

## POST /v3/Transcriptions

operationId: `CreateV3Transcriptions`

Creates a new transcription from either a sourceId or a mediaUrl. Either sourceId or mediaUrl must be provided, but not both.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Idempotency-Key` | header | string |  | A unique key to ensure idempotency. We recommend using UUID v7. Requests with the same key within the idempotency window return the original response. |

Request body (application/json): oneOf(`voice.v3.transcription.CreateRequestWithSourceId`, `voice.v3.transcription.CreateRequestWithMediaUrl`)

| Response | Description | Body |
|---|---|---|
| 202 | Transcription request accepted and will be processed asynchronously. Poll the statusUrl (or Location header) to track progress. | `voice.v3.transcription.LongRunningOperation202Response` |
| 400 | Bad Request | object |
| 401 | Unauthorized | object |
| 403 | Forbidden - account not eligible | object |
| 404 | Not Found - the referenced recording does not exist | object |
| 422 | Unprocessable Entity | object |
| 429 | Too Many Requests | object |
| 500 | Internal Server Error | object |
