# Twilio - Flex 1.0.0 — FlexV1InteractionChannelParticipant

## GET /v1/Interactions/{InteractionSid}/Channels/{ChannelSid}/Participants

operationId: `ListInteractionChannelParticipant`

List all Participants for a Channel.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `InteractionSid` | path | string | yes | The Interaction Sid for this channel. |
| `ChannelSid` | path | string | yes | The Channel Sid for this Participant. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Interactions/{InteractionSid}/Channels/{ChannelSid}/Participants

operationId: `CreateInteractionChannelParticipant`

Add a Participant to a Channel.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `InteractionSid` | path | string | yes | The Interaction Sid for the new Channel Participant. |
| `ChannelSid` | path | string | yes | The Channel Sid for the new Channel Participant. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Type` | `interaction_channel_participant_enum_type` | yes |  |
| `MediaProperties` | object | yes | JSON representing the Media Properties for the new Participant. |
| `RoutingProperties` | object |  | Object representing the Routing Properties for the new Participant. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `flex.v1.interaction.interaction_channel.interaction_channel_participant` |

## POST /v1/Interactions/{InteractionSid}/Channels/{ChannelSid}/Participants/{Sid}

operationId: `UpdateInteractionChannelParticipant`

Update an existing Channel Participant.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `InteractionSid` | path | string | yes | The Interaction Sid for this channel. |
| `ChannelSid` | path | string | yes | The Channel Sid for this Participant. |
| `Sid` | path | string | yes | The unique string created by Twilio to identify an Interaction Channel resource. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Status` | `interaction_channel_participant_enum_status` | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `flex.v1.interaction.interaction_channel.interaction_channel_participant` |
