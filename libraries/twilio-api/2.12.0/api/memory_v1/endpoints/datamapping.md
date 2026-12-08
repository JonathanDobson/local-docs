# Twilio Memory API 1.0 — DataMapping

## GET /v1/ControlPlane/Stores/{storeId}/DataMappings

operationId: `ListDataMappings`

List Data Mappings

Get a list of data mappings configured for this Memory Store.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |
| `pageSize` | query | integer |  | The maximum number of items to return per page, maximum of 100. |
| `pageToken` | query | string |  | The token for the page of results to retrieve. |
| `orderBy` | query | string enum: ASC, DESC |  | Either 'ASC' or 'DESC' to sort results ascending or descending respectively. |
| `type` | query | `DataMappingType` |  | Filter data mappings by type. |

| Response | Description | Body |
|---|---|---|
| 200 | DataMappings retrieved successfully. | `DataMappingList` |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## POST /v1/ControlPlane/Stores/{storeId}/DataMappings

operationId: `CreateDataMapping`

Create a Data Mapping

Create a new data mapping to connect an external data source to this Memory Store.
For `DATASET_CLOUDAPP` and `DATASET_WAREHOUSE` types, validates that all mapped Trait Groups and traits exist
and that dataset field data types match their respective mapped trait data types.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |

Request body (application/json): `CreateDataMappingInput`

| Response | Description | Body |
|---|---|---|
| 202 | Data mapping creation request accepted. | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 409 | Conflict (`Conflict`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## GET /v1/ControlPlane/Stores/{storeId}/DataMappings/{dataMappingId}

operationId: `FetchDataMapping`

Retrieve a Data Mapping

Retrieve the details of a specific data mapping by its unique ID.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |
| `dataMappingId` | path | string | yes | A unique DataMapping ID using Twilio Type ID (TTID) format |

| Response | Description | Body |
|---|---|---|
| 200 | Data mapping details retrieved successfully. | `DataMapping` |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## PATCH /v1/ControlPlane/Stores/{storeId}/DataMappings/{dataMappingId}

operationId: `PatchDataMapping`

Update a Data Mapping

Partially update a data mapping. Only the fields provided in the request body will be updated,
including replacing the entire contents of the `mappings` array.

For `DATASET_CLOUDAPP` and `DATASET_WAREHOUSE` types, validates that all mapped Trait Groups and traits exist
and that dataset field data types match their respective mapped trait data types.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |
| `dataMappingId` | path | string | yes | A unique DataMapping ID using Twilio Type ID (TTID) format |
| `If-Match` | header | string |  | Allows for optimistic concurrency control by making the request conditional. Server will only act if the resource's current Entity Tag (ETag) matches the one provided, preventing accidental overwrites. |

Request body (application/json): allOf(`DataMappingCore`)

| Response | Description | Body |
|---|---|---|
| 202 | Data mapping update request accepted. | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## DELETE /v1/ControlPlane/Stores/{storeId}/DataMappings/{dataMappingId}

operationId: `DeleteDataMapping`

Delete a Data Mapping

Delete a data mapping from the Memory Store. This action cannot be undone.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |
| `dataMappingId` | path | string | yes | A unique DataMapping ID using Twilio Type ID (TTID) format |

| Response | Description | Body |
|---|---|---|
| 202 | Data mapping deletion request accepted. | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |
