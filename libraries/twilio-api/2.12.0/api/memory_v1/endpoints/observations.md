# Twilio Memory API 1.0 — Observations

## GET /v1/Stores/{storeId}/Profiles/{profileId}/Observations

operationId: `ListProfileObservations`

List Observations

Retrieve a paginated list of transient observations for a specific profile. Observations are sorted by creation time in descending order by default. Results can be filtered by source parameter. Supports response compression for large datasets.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |
| `profileId` | path | string | yes | The unique identifier for the profile using Twilio Type ID (TTID) format. |
| `pageSize` | query | integer |  | The maximum number of items to return per page, maximum of 1000. |
| `pageToken` | query | string |  | The token for the page of results to retrieve. |
| `orderBy` | query | string enum: ASC, DESC |  | Either 'ASC' or 'DESC' to sort results ascending or descending respectively. |
| `source` | query | string |  | Filter by source. Allows letters, numbers, spaces, periods, underscores, hyphens, and forward slashes. |
| `createdAfter` | query | string (date-time) |  | Filter observations created after this timestamp (inclusive). |
| `createdBefore` | query | string (date-time) |  | Filter observations created before this timestamp (exclusive). |
| `conversationId` | query | `ConversationID` |  | Filter by conversation ID. Returns only items associated with the specified conversation. |
| `Accept-Encoding` | header | string |  | Compression algorithms supported by the client (e.g., gzip, deflate, br) |

| Response | Description | Body |
|---|---|---|
| 200 | A list of observations for the profile. | object |
| 301 | This resource has moved. (`MovedPermanently`) | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 401 | Unauthorized (`Unauthorized`) | `TwilioError` |
| 403 | Forbidden (`Forbidden`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## POST /v1/Stores/{storeId}/Profiles/{profileId}/Observations

operationId: `CreateProfileObservation`

Create Observations

Create one or more transient observations associated with the specified profile. Supports both single observation creation and batch creation of up to 10 observations. Supports request compression for large batch operations and response compression for the response. All observations will be automatically indexed for semantic search capabilities. The content can be up to 4KB in length and should contain relevant information about the profile. The createdAt and updatedAt timestamps will be automatically set to the current time. Each observation will be created with a unique ID in Twilio Type ID (TTID) format.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |
| `profileId` | path | string | yes | The unique identifier for the profile using Twilio Type ID (TTID) format. |
| `Accept-Encoding` | header | string |  | Compression algorithms supported by the client (e.g., gzip, deflate, br) |
| `Content-Encoding` | header | string enum: gzip, deflate, br, compress |  | Compression algorithm used for the request body (e.g., gzip, deflate, br) |

Request body (application/json): `CreateObservationsRequest`

| Response | Description | Body |
|---|---|---|
| 202 | Observation creation accepted and is being processed. | `ObservationCreatedResponse` |
| 308 | This resource has moved. (`PermanentRedirect`) | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 401 | Unauthorized (`Unauthorized`) | `TwilioError` |
| 403 | Forbidden (`Forbidden`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## GET /v1/Stores/{storeId}/Profiles/{profileId}/Observations/{observationId}

operationId: `FetchProfileObservation`

Retrieve Observation

Retrieve a specific transient observation by its ID for the given profile.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |
| `profileId` | path | string | yes | The unique identifier for the profile using Twilio Type ID (TTID) format. |
| `observationId` | path | `ObservationID` | yes | The observation ID. |

| Response | Description | Body |
|---|---|---|
| 200 | Observation retrieved successfully. | `ObservationInfo` |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 401 | Unauthorized (`Unauthorized`) | `TwilioError` |
| 403 | Forbidden (`Forbidden`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## PATCH /v1/Stores/{storeId}/Profiles/{profileId}/Observations/{observationId}

operationId: `PatchProfileObservation`

Update Observation

Update a specific transient observation by its ID. Only provided fields will be updated. The updated timestamp will be automatically set. This allows for selective updates without needing to provide all fields.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |
| `profileId` | path | string | yes | The unique identifier for the profile using Twilio Type ID (TTID) format. |
| `observationId` | path | `ObservationID` | yes | The observation ID. |

Request body (application/json): `ObservationBase`

| Response | Description | Body |
|---|---|---|
| 202 | Observation update accepted and is being processed. | object |
| 308 | This resource has moved. (`PermanentRedirect`) | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 401 | Unauthorized (`Unauthorized`) | `TwilioError` |
| 403 | Forbidden (`Forbidden`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## DELETE /v1/Stores/{storeId}/Profiles/{profileId}/Observations/{observationId}

operationId: `DeleteProfileObservation`

Delete Observation

Delete a specific transient observation by its ID. This action is irreversible.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |
| `profileId` | path | string | yes | The unique identifier for the profile using Twilio Type ID (TTID) format. |
| `observationId` | path | `ObservationID` | yes | The observation ID. |

| Response | Description | Body |
|---|---|---|
| 202 | Observation deletion accepted and is being processed. | object |
| 308 | This resource has moved. (`PermanentRedirect`) | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 401 | Unauthorized (`Unauthorized`) | `TwilioError` |
| 403 | Forbidden (`Forbidden`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## GET /v1/Stores/{storeId}/Profiles/{profileId}/Observations/{observationId}/Revisions

operationId: `ListObservationRevisions`

List Observation Revisions

Retrieve a chronologically ordered list of all past revisions of a specific observation by its ID. Revisions represent the complete history of updates and modifications made to an observation, with each revision capturing the full state at the time of change. Revisions are sorted by update time in descending order (newest first), allowing you to track how an observation has evolved through updates over time.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |
| `profileId` | path | string | yes | The unique identifier for the profile using Twilio Type ID (TTID) format. |
| `observationId` | path | `ObservationID` | yes | The observation ID. |
| `pageSize` | query | integer |  | The maximum number of items to return per page, maximum of 1000. |
| `pageToken` | query | string |  | The token for the page of results to retrieve. |
| `Accept-Encoding` | header | string |  | Compression algorithms supported by the client (e.g., gzip, deflate, br) |

| Response | Description | Body |
|---|---|---|
| 200 | A chronologically ordered list of observation revisions. | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 401 | Unauthorized (`Unauthorized`) | `TwilioError` |
| 403 | Forbidden (`Forbidden`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |
