# Twilio - Flex 1.0.0 — FlexV1InteractionTransfer

## POST /v1/Interactions/{InteractionSid}/Channels/{ChannelSid}/Transfers

operationId: `CreateInteractionTransfer`

Create a new Transfer.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `InteractionSid` | path | string | yes | The Interaction Sid for the Interaction |
| `ChannelSid` | path | string | yes | The Channel Sid for the Channel. |

Request body (application/json): object

| Response | Description | Body |
|---|---|---|
| 201 | Created | `flex.v1.interaction.interaction_channel.interaction_transfer` |

## GET /v1/Interactions/{InteractionSid}/Channels/{ChannelSid}/Transfers/{Sid}

operationId: `FetchInteractionTransfer`

Fetch a specific Transfer by SID.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `InteractionSid` | path | string | yes | The Interaction Sid for this channel. |
| `ChannelSid` | path | string | yes | The Channel Sid for this Transfer. |
| `Sid` | path | string | yes | The unique string created by Twilio to identify a Transfer resource. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `flex.v1.interaction.interaction_channel.interaction_transfer` |

## POST /v1/Interactions/{InteractionSid}/Channels/{ChannelSid}/Transfers/{Sid}

operationId: `UpdateInteractionTransfer`

Update an existing Transfer.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `InteractionSid` | path | string | yes | The Interaction Sid for this channel. |
| `ChannelSid` | path | string | yes | The Channel Sid for this Transfer. |
| `Sid` | path | string | yes | The unique string created by Twilio to identify a Transfer resource. |

Request body (application/json): object

| Response | Description | Body |
|---|---|---|
| 200 | OK | `flex.v1.interaction.interaction_channel.interaction_transfer` |
