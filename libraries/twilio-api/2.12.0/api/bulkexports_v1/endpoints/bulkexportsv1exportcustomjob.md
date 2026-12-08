# Twilio - Bulkexports 1.0.0 — BulkexportsV1ExportCustomJob

## GET /v1/Exports/{ResourceType}/Jobs

operationId: `ListExportCustomJob`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ResourceType` | path | string | yes | The type of communication – Messages, Calls, Conferences, and Participants |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Exports/{ResourceType}/Jobs

operationId: `CreateExportCustomJob`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ResourceType` | path | string | yes | The type of communication – Messages or Calls, Conferences, and Participants |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `StartDay` | string | yes | The start day for the custom export specified as a string in the format of yyyy-mm-dd |
| `EndDay` | string | yes | The end day for the custom export specified as a string in the format of yyyy-mm-dd. End day is inclusive and must be 2 days earlier than the current UTC day. |
| `FriendlyName` | string | yes | The friendly name specified when creating the job |
| `WebhookUrl` | string |  | The optional webhook url called on completion of the job. If this is supplied, `WebhookMethod` must also be supplied. If you set neither webhook nor email, you will have to check your job's status manually. |
| `WebhookMethod` | string |  | This is the method used to call the webhook on completion of the job. If this is supplied, `WebhookUrl` must also be supplied. |
| `Email` | string |  | The optional email to send the completion notification to. You can set both webhook, and email, or one or the other. If you set neither, the job will run but you will have to query to determine your job's status. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `bulkexports.v1.export.export_custom_job` |
