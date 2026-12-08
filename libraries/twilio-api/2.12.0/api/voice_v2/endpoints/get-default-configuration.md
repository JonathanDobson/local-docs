# Twilio API definition for public-api voice 0.0.1 — Get Default Configuration

## GET /v2/Configurations/{Type}/Default

operationId: `FetchDefaultConfiguration`

Get the Default Configuration

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Type` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Success | `voice.v2.configuration.response` |
| 400 | Bad Input | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 401 | Unauthorized | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 404 | Not Found | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 500 | Internal Server Error | `voice.v2.configuration.TwilioServiceErrorResponse` |
