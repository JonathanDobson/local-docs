# Twilio - Lookups 1.0.0 — untagged

## POST /v2/batch/query

operationId: `CreateBulkLookup`

In Request Bulk

Discussions made regarding how to help the customer to correlation request and response objects:
- Respecting the natural order (requests vs. response)
- Using phone numbers as unique key
- Adding a correlation_id key

Request body (application/json): object

| Field | Type | Required | Description |
|---|---|---|---|
| `phone_numbers` | array of `LookupBatchRequest` |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## GET /v2/RateLimits

operationId: `FetchLookupAccountRateLimits`

Get account rate limits

Retrieve the list of rate limits for all fields (if any)
It returns also the twilio rate limits.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Fields` | query | array of string |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
| 400 | Bad Request | object |

## GET /v2/RateLimits/Fields/{Field}/Bucket/{Bucket}

operationId: `FetchLookupRateLimit`

Get rate limit

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Field` | path | string | yes | bucket name |
| `Bucket` | path | string | yes | bucket name |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `RateLimitResponse` |
| 400 | Bad Request | object |
| 404 | Not Found | object |

## PUT /v2/RateLimits/Fields/{Field}/Bucket/{Bucket}

operationId: `UpdateLookupRateLimit`

Upsert rate limit

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Field` | path | string | yes | field name |
| `Bucket` | path | string | yes | bucket name |

Request body (application/json): `RateLimitRequest`

| Response | Description | Body |
|---|---|---|
| 200 | OK | `RateLimitResponse` |
| 400 | Bad Request | object |

## DELETE /v2/RateLimits/Fields/{Field}/Bucket/{Bucket}

operationId: `DeleteLookupRateLimit`

Delete rate limit

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Field` | path | string | yes | bucket name |
| `Bucket` | path | string | yes | bucket name |

| Response | Description | Body |
|---|---|---|
| 204 | No Content |  |
| 400 | Bad Request | object |

## GET /v2/PhoneNumbers/{PhoneNumber}/Overrides/{Field}

operationId: `FetchLookupPhoneNumberOverrides`

Get Overrides for a Phone Number for a specific field.

Retrieve an Override for a specific package and phone number.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Field` | path | string | yes |  |
| `PhoneNumber` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `OverridesResponse` |
| 400 | Bad Request | object |
| 404 | Not Found | object |

## POST /v2/PhoneNumbers/{PhoneNumber}/Overrides/{Field}

operationId: `CreateLookupPhoneNumberOverrides`

Create Override for a Phone Number for a specific field

Create an Override for a specific package and phone number.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Field` | path | string | yes |  |
| `PhoneNumber` | path | string | yes |  |

Request body (application/json): `OverridesRequest`

| Response | Description | Body |
|---|---|---|
| 201 | Created | `OverridesResponse` |
| 400 | Bad Request | object |

## PUT /v2/PhoneNumbers/{PhoneNumber}/Overrides/{Field}

operationId: `UpdateLookupPhoneNumberOverrides`

Update Override for a Phone Number for a specific field

Update an Override for a specific package and phone number.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Field` | path | string | yes |  |
| `PhoneNumber` | path | string | yes |  |

Request body (application/json): `OverridesRequest`

| Response | Description | Body |
|---|---|---|
| 200 | OK | `OverridesResponse` |
| 400 | Bad Request | object |
| 404 | Not Found | object |

## DELETE /v2/PhoneNumbers/{PhoneNumber}/Overrides/{Field}

operationId: `DeleteLookupPhoneNumberOverrides`

Delete an Override for a Phone Number for a specific field

Delete an Override for a specific package and phone number.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Field` | path | string | yes |  |
| `PhoneNumber` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 204 | No Content |  |
| 400 | Bad Request | object |
