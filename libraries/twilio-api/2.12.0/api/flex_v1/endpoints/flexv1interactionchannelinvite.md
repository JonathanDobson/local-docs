# Twilio - Flex 1.0.0 — FlexV1InteractionChannelInvite

## GET /v1/Interactions/{InteractionSid}/Channels/{ChannelSid}/Invites

operationId: `ListInteractionChannelInvite`

List all Invites for a Channel.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `InteractionSid` | path | string | yes | The Interaction SID for this Channel. |
| `ChannelSid` | path | string | yes | The Channel SID for this Participant. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Interactions/{InteractionSid}/Channels/{ChannelSid}/Invites

operationId: `CreateInteractionChannelInvite`

Invite an Agent or a TaskQueue to a Channel.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `InteractionSid` | path | string | yes | The Interaction SID for this Channel. |
| `ChannelSid` | path | string | yes | The Channel SID for this Invite. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Routing` | object | yes | The Interaction's routing logic. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `flex.v1.interaction.interaction_channel.interaction_channel_invite` |
