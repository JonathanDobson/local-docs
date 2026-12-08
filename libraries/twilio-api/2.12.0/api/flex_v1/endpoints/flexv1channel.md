# Twilio - Flex 1.0.0 — FlexV1Channel

## GET /v1/Channels

operationId: `ListChannel`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Channels

operationId: `CreateChannel`

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FlexFlowSid` | string | yes | The SID of the Flex Flow. |
| `Identity` | string | yes | The `identity` value that uniquely identifies the new resource's chat User. |
| `ChatUserFriendlyName` | string | yes | The chat participant's friendly name. |
| `ChatFriendlyName` | string | yes | The chat channel's friendly name. |
| `Target` | string |  | The Target Contact Identity, for example the phone number of an SMS. |
| `ChatUniqueName` | string |  | The chat channel's unique name. |
| `PreEngagementData` | string |  | The pre-engagement data. |
| `TaskSid` | string |  | The SID of the TaskRouter Task. Only valid when integration type is `task`. `null` for integration types `studio` & `external` |
| `TaskAttributes` | string |  | The Task attributes to be added for the TaskRouter Task. |
| `LongLived` | boolean |  | Whether to create the channel as long-lived. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `flex.v1.channel` |

## GET /v1/Channels/{Sid}

operationId: `FetchChannel`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Flex chat channel resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `flex.v1.channel` |

## DELETE /v1/Channels/{Sid}

operationId: `DeleteChannel`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Flex chat channel resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
