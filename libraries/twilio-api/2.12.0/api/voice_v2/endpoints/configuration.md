# Twilio API definition for public-api voice 0.0.1 — Configuration

## GET /v2/Configurations/{Type}/{IdOrUniqueName}

operationId: `FetchConfiguration`

Get a Configuration by Id or UniqueName

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Type` | path | string | yes |  |
| `IdOrUniqueName` | path | string | yes | Config id or unique name |

| Response | Description | Body |
|---|---|---|
| 200 | Success | `voice.v2.configuration.response` |
| 400 | Bad Input | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 401 | Unauthorized | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 404 | Not Found | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 500 | Internal Server Error | `voice.v2.configuration.TwilioServiceErrorResponse` |

## PUT /v2/Configurations/{Type}/{IdOrUniqueName}

operationId: `UpdateConfiguration`

Update a Configuration by Id

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Type` | path | string | yes |  |
| `IdOrUniqueName` | path | string | yes |  |

Request body (application/json): `voice.v2.configuration.request`

| Response | Description | Body |
|---|---|---|
| 200 | Success | `voice.v2.configuration.response` |
| 400 | Bad Input | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 401 | Unauthorized | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 404 | Not Found | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 500 | Internal Server Error | `voice.v2.configuration.TwilioServiceErrorResponse` |

## DELETE /v2/Configurations/{Type}/{IdOrUniqueName}

operationId: `DeleteConfiguration`

Delete a Configuration by Id

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Type` | path | string | yes |  |
| `IdOrUniqueName` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 204 | No Content |  |
| 400 | Bad Input | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 401 | Unauthorized | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 404 | Not Found | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 500 | Internal Server Error | `voice.v2.configuration.TwilioServiceErrorResponse` |

## POST /v2/Configurations/{Type}

operationId: `CreateConfiguration`

Create a Configuration

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Type` | path | string | yes |  |

Request body (application/json): `voice.v2.configuration.request`

| Response | Description | Body |
|---|---|---|
| 201 | Success | `voice.v2.configuration.response` |
| 400 | Bad Input | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 401 | Unauthorized | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 404 | Not Found | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 500 | Internal Server Error | `voice.v2.configuration.TwilioServiceErrorResponse` |
