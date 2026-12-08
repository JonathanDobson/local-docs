# Twilio Knowledge API 1.0 — Operations

## GET /v2/ControlPlane/Operations/{operationId}

operationId: `FetchOperation`

Get Operation Status

Retrieve the status and result of an asynchronous operation.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `operationId` | path | string | yes | The operation ID returned from a write endpoint. |

| Response | Description | Body |
|---|---|---|
| 200 | Operation status retrieved successfully. | `OperationStatus` |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |
