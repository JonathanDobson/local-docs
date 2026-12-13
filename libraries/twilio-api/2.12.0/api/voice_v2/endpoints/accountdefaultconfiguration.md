# Twilio API definition for public-api voice 0.0.1 — AccountDefaultConfiguration

## GET /v2/AccountDefaultConfiguration/{Type}

operationId: `FetchAccountDefaultConfiguration`

Get the Account Default Configuration

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Type` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Success | `voice.v2.account_default_configuration.response` |
| 400 | Bad Input | `voice.v2.account_default_configuration.TwilioServiceErrorResponse` |
| 401 | Unauthorized | `voice.v2.account_default_configuration.TwilioServiceErrorResponse` |
| 404 | Not Found | `voice.v2.account_default_configuration.TwilioServiceErrorResponse` |
| 500 | Internal Server Error | `voice.v2.account_default_configuration.TwilioServiceErrorResponse` |

## POST /v2/AccountDefaultConfiguration/{Type}

operationId: `CreateAccountDefaultConfiguration`

Create an Account Default Configuration

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Type` | path | string | yes |  |

Request body (application/json): `voice.v2.account_default_configuration.request`

| Response | Description | Body |
|---|---|---|
| 201 | Created | `voice.v2.account_default_configuration.response` |
| 400 | Bad Input | `voice.v2.account_default_configuration.TwilioServiceErrorResponse` |
| 401 | Unauthorized | `voice.v2.account_default_configuration.TwilioServiceErrorResponse` |
| 409 | Conflict - Account Default Configuration already exists | `voice.v2.account_default_configuration.TwilioServiceErrorResponse` |
| 422 | Unprocessable Entity | `voice.v2.account_default_configuration.TwilioServiceErrorResponse` |
| 500 | Internal Server Error | `voice.v2.account_default_configuration.TwilioServiceErrorResponse` |

## PUT /v2/AccountDefaultConfiguration/{Type}

operationId: `UpdateAccountDefaultConfiguration`

Update the Account Default Configuration

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Type` | path | string | yes |  |

Request body (application/json): `voice.v2.account_default_configuration.request`

| Response | Description | Body |
|---|---|---|
| 200 | Success | `voice.v2.account_default_configuration.response` |
| 400 | Bad Input | `voice.v2.account_default_configuration.TwilioServiceErrorResponse` |
| 401 | Unauthorized | `voice.v2.account_default_configuration.TwilioServiceErrorResponse` |
| 404 | Not Found | `voice.v2.account_default_configuration.TwilioServiceErrorResponse` |
| 412 | Precondition Failed - ETag mismatch | `voice.v2.account_default_configuration.TwilioServiceErrorResponse` |
| 500 | Internal Server Error | `voice.v2.account_default_configuration.TwilioServiceErrorResponse` |

## DELETE /v2/AccountDefaultConfiguration/{Type}

operationId: `DeleteAccountDefaultConfiguration`

Delete the Account Default Configuration

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Type` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 204 | No Content |  |
| 400 | Bad Input | `voice.v2.account_default_configuration.TwilioServiceErrorResponse` |
| 401 | Unauthorized | `voice.v2.account_default_configuration.TwilioServiceErrorResponse` |
| 404 | Not Found | `voice.v2.account_default_configuration.TwilioServiceErrorResponse` |
| 500 | Internal Server Error | `voice.v2.account_default_configuration.TwilioServiceErrorResponse` |
