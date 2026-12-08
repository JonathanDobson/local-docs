# Twilio - Flex 1.0.0 — FlexV1WebChannel

## GET /v1/WebChannels

operationId: `ListWebChannel`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/WebChannels

operationId: `CreateWebChannel`

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FlexFlowSid` | string | yes | The SID of the Flex Flow. |
| `Identity` | string | yes | The chat identity. |
| `CustomerFriendlyName` | string | yes | The chat participant's friendly name. |
| `ChatFriendlyName` | string | yes | The chat channel's friendly name. |
| `ChatUniqueName` | string |  | The chat channel's unique name. |
| `PreEngagementData` | string |  | The pre-engagement data. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `flex.v1.web_channel` |

## GET /v1/WebChannels/{Sid}

operationId: `FetchWebChannel`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the WebChannel resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `flex.v1.web_channel` |

## POST /v1/WebChannels/{Sid}

operationId: `UpdateWebChannel`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the WebChannel resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `ChatStatus` | `web_channel_enum_chat_status` |  |  |
| `PostEngagementData` | string |  | The post-engagement data. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `flex.v1.web_channel` |

## DELETE /v1/WebChannels/{Sid}

operationId: `DeleteWebChannel`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the WebChannel resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
