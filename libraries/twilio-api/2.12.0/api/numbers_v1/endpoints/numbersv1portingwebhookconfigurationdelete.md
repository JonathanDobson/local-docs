# Twilio - Numbers 1.0.0 — NumbersV1PortingWebhookConfigurationDelete

## DELETE /v1/Porting/Configuration/Webhook/{WebhookType}

operationId: `DeletePortingWebhookConfigurationDelete`

Allows the client to delete a webhook configuration.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WebhookType` | path | `porting_webhook_configuration_delete_enum_webhook_type` | yes | The webhook type for the configuration to be delete. `PORT_IN`, `PORT_OUT` |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
