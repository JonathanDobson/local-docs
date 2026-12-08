# Twilio API definition for public-api voice 0.0.1 — Create or Update Default Configuration

## POST /v2/Configurations/{Type}/Default

operationId: `CreateOrUpdateDefaultConfiguration`

Create/Update a Default Configuration

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Type` | path | string | yes |  |

Request body (application/json): object

| Field | Type | Required | Description |
|---|---|---|---|
| `configuration_id` | string |  |  |

| Response | Description | Body |
|---|---|---|
| 204 | No Content |  |
| 400 | Bad Input | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 401 | Unauthorized | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 404 | Not Found | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 500 | Internal Server Error | `voice.v2.configuration.TwilioServiceErrorResponse` |
