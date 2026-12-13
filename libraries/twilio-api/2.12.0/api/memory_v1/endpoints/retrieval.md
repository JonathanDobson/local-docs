# Twilio Memory API 1.0 — Retrieval

## POST /v1/Stores/{storeId}/Profiles/Lookup

operationId: `CreateProfilesLookup`

Lookup Profiles

Find profiles that contain a specific identifier value (for example a phone number or email address). Submit an identifier object specifying the `idType` and `value`. The value is normalized using the configured identity resolution settings (such as phone number formatting) prior to matching. Multiple matches are returned if more than one profile is associated with the identifier. Returns canonical profile IDs (the earliest ID if profiles have been merged) along with the normalized value actually searched.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |

Request body (application/json): `Identifier`

| Response | Description | Body |
|---|---|---|
| 200 | A list of profiles found. | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 401 | Unauthorized (`Unauthorized`) | `TwilioError` |
| 403 | Forbidden (`Forbidden`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## POST /v1/Stores/{storeId}/Profiles/{profileId}/Recall

operationId: `CreateFetchProfileMemory`

Retrieve Memories

Tailored memory retrieval for agentic workloads. Supports hybrid semantic search, date ranges, and configurable result limits for different memory types. This endpoint is optimized for conversational AI and memory retrieval use cases. If a query is not specified then one is inferred from the conversation context. If neither a query nor a conversationId is provided, results are returned in most-recent order without relevance scores.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |
| `profileId` | path | string | yes | The unique identifier for the profile using Twilio Type ID (TTID) format. |
| `Accept-Encoding` | header | string |  | Compression algorithms supported by the client (e.g., gzip, deflate, br) |
| `Content-Encoding` | header | string enum: gzip, deflate, br, compress |  | Compression algorithm used for the request body (e.g., gzip, deflate, br) |

Request body (application/json): `MemoryRetrievalRequest`

| Response | Description | Body |
|---|---|---|
| 200 | Memory retrieval results returned successfully. | `MemoryRetrievalResponse` |
| 308 | This resource has moved. (`PermanentRedirect`) | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 401 | Unauthorized (`Unauthorized`) | `TwilioError` |
| 403 | Forbidden (`Forbidden`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |
