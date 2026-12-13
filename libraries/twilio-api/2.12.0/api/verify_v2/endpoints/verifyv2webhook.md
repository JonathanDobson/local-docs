# Twilio - Verify 1.0.0 — VerifyV2Webhook

## GET /v2/Services/{ServiceSid}/Webhooks

operationId: `ListWebhook`

Retrieve a list of all Webhooks for a Service.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The unique SID identifier of the Service. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v2/Services/{ServiceSid}/Webhooks

operationId: `CreateWebhook`

Create a new Webhook for the Service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The unique SID identifier of the Service. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes | The string that you assigned to describe the webhook. **This value should not contain PII.** |
| `EventTypes` | array of string | yes | The array of events that this Webhook is subscribed to. Possible event types: `*, factor.deleted, factor.created, factor.verified, challenge.approved, challenge.denied` |
| `WebhookUrl` | string | yes | The URL associated with this Webhook. |
| `Status` | `webhook_enum_status` |  |  |
| `Version` | `webhook_enum_version` |  |  |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `verify.v2.service.webhook` |

## GET /v2/Services/{ServiceSid}/Webhooks/{Sid}

operationId: `FetchWebhook`

Fetch a specific Webhook.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The unique SID identifier of the Service. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Webhook resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `verify.v2.service.webhook` |

## POST /v2/Services/{ServiceSid}/Webhooks/{Sid}

operationId: `UpdateWebhook`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The unique SID identifier of the Service. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Webhook resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | The string that you assigned to describe the webhook. **This value should not contain PII.** |
| `EventTypes` | array of string |  | The array of events that this Webhook is subscribed to. Possible event types: `*, factor.deleted, factor.created, factor.verified, challenge.approved, challenge.denied` |
| `WebhookUrl` | string |  | The URL associated with this Webhook. |
| `Status` | `webhook_enum_status` |  |  |
| `Version` | `webhook_enum_version` |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `verify.v2.service.webhook` |

## DELETE /v2/Services/{ServiceSid}/Webhooks/{Sid}

operationId: `DeleteWebhook`

Delete a specific Webhook.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The unique SID identifier of the Service. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Webhook resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
