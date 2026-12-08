# Twilio - Flex 1.0.0 — FlexV1Configuration

## GET /v1/Configuration

operationId: `FetchConfiguration`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `UiVersion` | query | string |  | The Pinned UI version of the Configuration resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `flex.v1.configuration` |

## POST /v1/Configuration

operationId: `UpdateConfiguration`

Request body (application/json): object

| Response | Description | Body |
|---|---|---|
| 200 | OK | `flex.v1.configuration` |
