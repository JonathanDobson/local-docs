# Twilio - Flex 1.0.0 — FlexV1PluginConfiguration

## GET /v1/PluginService/Configurations

operationId: `ListPluginConfiguration`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Flex-Metadata` | header | string |  | The Flex-Metadata HTTP request header |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/PluginService/Configurations

operationId: `CreatePluginConfiguration`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Flex-Metadata` | header | string |  | The Flex-Metadata HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Name` | string | yes | The Flex Plugin Configuration's name. |
| `Plugins` | array of |  | A list of objects that describe the plugin versions included in the configuration. Each object contains the sid of the plugin version. |
| `Description` | string |  | The Flex Plugin Configuration's description. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `flex.v1.plugin_configuration` |

## GET /v1/PluginService/Configurations/{Sid}

operationId: `FetchPluginConfiguration`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Flex Plugin Configuration resource to fetch. |
| `Flex-Metadata` | header | string |  | The Flex-Metadata HTTP request header |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `flex.v1.plugin_configuration` |
