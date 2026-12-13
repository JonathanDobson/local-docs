# Twilio - Flex 1.0.0 — FlexV1Interaction

## GET /v1/Interactions/{Sid}

operationId: `FetchInteraction`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Interaction resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `flex.v1.interaction` |

## POST /v1/Interactions/{Sid}

operationId: `UpdateInteraction`

Updates an interaction.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Interaction resource to fetch. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `WebhookTtid` | string |  | The unique identifier for Interaction level webhook |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `flex.v1.interaction` |

## POST /v1/Interactions

operationId: `CreateInteraction`

Create a new Interaction.

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Channel` | object | yes | The Interaction's channel. |
| `Routing` | object |  | The Interaction's routing logic. |
| `InteractionContextSid` | string |  | The Interaction context sid is used for adding a context lookup sid |
| `WebhookTtid` | string |  | The unique identifier for Interaction level webhook |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `flex.v1.interaction` |
