# Twilio - Flex 1.0.0 — FlexV1PluginRelease

## GET /v1/PluginService/Releases

operationId: `ListPluginRelease`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Flex-Metadata` | header | string |  | The Flex-Metadata HTTP request header |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/PluginService/Releases

operationId: `CreatePluginRelease`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Flex-Metadata` | header | string |  | The Flex-Metadata HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `ConfigurationId` | string | yes | The SID or the Version of the Flex Plugin Configuration to release. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `flex.v1.plugin_release` |

## GET /v1/PluginService/Releases/{Sid}

operationId: `FetchPluginRelease`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Flex Plugin Release resource to fetch. |
| `Flex-Metadata` | header | string |  | The Flex-Metadata HTTP request header |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `flex.v1.plugin_release` |
