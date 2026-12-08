# Twilio Memory API 1.0 — ConversationSummaries

## GET /v1/Stores/{storeId}/Profiles/{profileId}/ConversationSummaries

operationId: `ListProfileConversationSummaries`

List Conversation Summaries

Retrieve a paginated list of conversation summaries for a specific profile.  Supports response compression for large datasets.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |
| `profileId` | path | string | yes | The unique identifier for the profile using Twilio Type ID (TTID) format. |
| `pageSize` | query | integer |  | The maximum number of items to return per page, maximum of 1000. |
| `pageToken` | query | string |  | The token for the page of results to retrieve. |
| `conversationId` | query | `ConversationID` |  | Filter by conversation ID. Returns only items associated with the specified conversation. |
| `Accept-Encoding` | header | string |  | Compression algorithms supported by the client (e.g., gzip, deflate, br) |

| Response | Description | Body |
|---|---|---|
| 200 | A list of conversation summaries for the profile. | object |
| 301 | This resource has moved. (`MovedPermanently`) | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 401 | Unauthorized (`Unauthorized`) | `TwilioError` |
| 403 | Forbidden (`Forbidden`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## POST /v1/Stores/{storeId}/Profiles/{profileId}/ConversationSummaries

operationId: `CreateProfileConversationSummary`

Create Conversation Summaries

Create one or more conversation summaries associated with the specified profile. Supports both single summary creation and batch creation of up to 10 summaries. Supports request compression for large batch operations and response compression for the response. All summaries will be automatically indexed for semantic search capabilities. The content summary can be up to 4KB in length. Each summary will be created with a unique ID in Twilio Type ID (TTID) format.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |
| `profileId` | path | string | yes | The unique identifier for the profile using Twilio Type ID (TTID) format. |
| `Accept-Encoding` | header | string |  | Compression algorithms supported by the client (e.g., gzip, deflate, br) |
| `Content-Encoding` | header | string enum: gzip, deflate, br, compress |  | Compression algorithm used for the request body (e.g., gzip, deflate, br) |

Request body (application/json): `CreateSummariesRequest`

| Response | Description | Body |
|---|---|---|
| 202 | Conversation summary creation accepted and is being processed. | `SummariesCreatedResponse` |
| 308 | This resource has moved. (`PermanentRedirect`) | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 401 | Unauthorized (`Unauthorized`) | `TwilioError` |
| 403 | Forbidden (`Forbidden`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## GET /v1/Stores/{storeId}/Profiles/{profileId}/ConversationSummaries/{summaryId}

operationId: `FetchProfileConversationSummary`

Retrieve Conversation Summary

Retrieve a specific conversation summary by its ID for the given profile.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |
| `profileId` | path | string | yes | The unique identifier for the profile using Twilio Type ID (TTID) format. |
| `summaryId` | path | `SummaryID` | yes | The summary ID. |

| Response | Description | Body |
|---|---|---|
| 200 | Conversation summary retrieved successfully. | `SummaryInfo` |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 401 | Unauthorized (`Unauthorized`) | `TwilioError` |
| 403 | Forbidden (`Forbidden`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## PATCH /v1/Stores/{storeId}/Profiles/{profileId}/ConversationSummaries/{summaryId}

operationId: `PatchProfileConversationSummary`

Update Conversation Summary

Partially update a specific conversation summary by its ID. Only provided fields will be updated. The updated timestamp will be automatically set. This allows for selective updates without needing to provide all fields.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |
| `profileId` | path | string | yes | The unique identifier for the profile using Twilio Type ID (TTID) format. |
| `summaryId` | path | `SummaryID` | yes | The summary ID. |

Request body (application/json): `SummaryCorePatch`

| Response | Description | Body |
|---|---|---|
| 202 | Conversation summary update accepted and is being processed. | object |
| 308 | This resource has moved. (`PermanentRedirect`) | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 401 | Unauthorized (`Unauthorized`) | `TwilioError` |
| 403 | Forbidden (`Forbidden`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## DELETE /v1/Stores/{storeId}/Profiles/{profileId}/ConversationSummaries/{summaryId}

operationId: `DeleteProfileConversationSummary`

Delete Conversation Summary

Delete a specific conversation summary by its ID. This action is irreversible.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |
| `profileId` | path | string | yes | The unique identifier for the profile using Twilio Type ID (TTID) format. |
| `summaryId` | path | `SummaryID` | yes | The summary ID. |

| Response | Description | Body |
|---|---|---|
| 202 | Conversation summary deletion accepted and is being processed. | object |
| 308 | This resource has moved. (`PermanentRedirect`) | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 401 | Unauthorized (`Unauthorized`) | `TwilioError` |
| 403 | Forbidden (`Forbidden`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |
