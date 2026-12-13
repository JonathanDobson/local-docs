# Twilio - Flex 1.0.0 — FlexV1InteractionChannel

## GET /v1/Interactions/{InteractionSid}/Channels/{Sid}

operationId: `FetchInteractionChannel`

Fetch a Channel for an Interaction.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `InteractionSid` | path | string | yes | The unique string created by Twilio to identify an Interaction resource, prefixed with KD. |
| `Sid` | path | string | yes | The unique string created by Twilio to identify an Interaction Channel resource, prefixed with UO. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `flex.v1.interaction.interaction_channel` |

## POST /v1/Interactions/{InteractionSid}/Channels/{Sid}

operationId: `UpdateInteractionChannel`

Update an existing Interaction Channel.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `InteractionSid` | path | string | yes | The unique string created by Twilio to identify an Interaction resource, prefixed with KD. |
| `Sid` | path | string | yes | The unique string created by Twilio to identify an Interaction Channel resource, prefixed with UO. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Status` | `interaction_channel_enum_update_channel_status` | yes |  |
| `Routing` | object |  | It changes the state of associated tasks. Routing status is required, When the channel status is set to `inactive`. Allowed Value for routing status is `closed`. Otherwise Optional, if not specified, all tasks will be set to `wrapping`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `flex.v1.interaction.interaction_channel` |

## GET /v1/Interactions/{InteractionSid}/Channels

operationId: `ListInteractionChannel`

List all Channels for an Interaction.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `InteractionSid` | path | string | yes | The unique string created by Twilio to identify an Interaction resource, prefixed with KD. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
