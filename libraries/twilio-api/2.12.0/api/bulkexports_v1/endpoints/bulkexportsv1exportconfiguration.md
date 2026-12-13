# Twilio - Bulkexports 1.0.0 — BulkexportsV1ExportConfiguration

## GET /v1/Exports/{ResourceType}/Configuration

operationId: `FetchExportConfiguration`

Fetch a specific Export Configuration.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ResourceType` | path | string | yes | The type of communication – Messages, Calls, Conferences, and Participants |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `bulkexports.v1.export_configuration` |

## POST /v1/Exports/{ResourceType}/Configuration

operationId: `UpdateExportConfiguration`

Update a specific Export Configuration.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ResourceType` | path | string | yes | The type of communication – Messages, Calls, Conferences, and Participants |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Enabled` | boolean |  | If true, Twilio will automatically generate every day's file when the day is over. |
| `WebhookUrl` | string (uri) |  | Stores the URL destination for the method specified in webhook_method. |
| `WebhookMethod` | string |  | Sets whether Twilio should call a webhook URL when the automatic generation is complete, using GET or POST. The actual destination is set in the webhook_url |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `bulkexports.v1.export_configuration` |
