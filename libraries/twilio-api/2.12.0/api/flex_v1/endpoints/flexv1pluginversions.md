# Twilio - Flex 1.0.0 — FlexV1PluginVersions

## GET /v1/PluginService/Plugins/{PluginSid}/Versions

operationId: `ListPluginVersion`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PluginSid` | path | string | yes | The SID of the Flex Plugin the resource to belongs to. |
| `Flex-Metadata` | header | string |  | The Flex-Metadata HTTP request header |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/PluginService/Plugins/{PluginSid}/Versions

operationId: `CreatePluginVersion`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PluginSid` | path | string | yes | The SID of the Flex Plugin the resource to belongs to. |
| `Flex-Metadata` | header | string |  | The Flex-Metadata HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Version` | string | yes | The Flex Plugin Version's version. |
| `PluginUrl` | string (uri) | yes | The URL of the Flex Plugin Version bundle |
| `Changelog` | string |  | The changelog of the Flex Plugin Version. |
| `Private` | boolean |  | Whether this Flex Plugin Version requires authorization. |
| `CliVersion` | string |  | The version of Flex Plugins CLI used to create this plugin |
| `ValidateStatus` | string |  | The validation status of the plugin, indicating whether it has been validated |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `flex.v1.plugin.plugin_version` |

## GET /v1/PluginService/Plugins/{PluginSid}/Versions/{Sid}

operationId: `FetchPluginVersion`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PluginSid` | path | string | yes | The SID of the Flex Plugin the resource to belongs to. |
| `Sid` | path | string | yes | The SID of the Flex Plugin Version resource to fetch. |
| `Flex-Metadata` | header | string |  | The Flex-Metadata HTTP request header |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `flex.v1.plugin.plugin_version` |
