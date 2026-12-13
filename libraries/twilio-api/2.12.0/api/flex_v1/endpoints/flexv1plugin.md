# Twilio - Flex 1.0.0 — FlexV1Plugin

## GET /v1/PluginService/Plugins

operationId: `ListPlugin`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Flex-Metadata` | header | string |  | The Flex-Metadata HTTP request header |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/PluginService/Plugins

operationId: `CreatePlugin`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Flex-Metadata` | header | string |  | The Flex-Metadata HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `UniqueName` | string | yes | The Flex Plugin's unique name. |
| `FriendlyName` | string |  | The Flex Plugin's friendly name. |
| `Description` | string |  | A descriptive string that you create to describe the plugin resource. It can be up to 500 characters long |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `flex.v1.plugin` |

## GET /v1/PluginService/Plugins/{Sid}

operationId: `FetchPlugin`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Flex Plugin resource to fetch. |
| `Flex-Metadata` | header | string |  | The Flex-Metadata HTTP request header |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `flex.v1.plugin` |

## POST /v1/PluginService/Plugins/{Sid}

operationId: `UpdatePlugin`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Flex Plugin resource to update. |
| `Flex-Metadata` | header | string |  | The Flex-Metadata HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | The Flex Plugin's friendly name. |
| `Description` | string |  | A descriptive string that you update to describe the plugin resource. It can be up to 500 characters long |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `flex.v1.plugin` |
