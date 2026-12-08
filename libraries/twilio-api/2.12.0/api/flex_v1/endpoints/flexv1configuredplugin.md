# Twilio - Flex 1.0.0 — FlexV1ConfiguredPlugin

## GET /v1/PluginService/Configurations/{ConfigurationSid}/Plugins

operationId: `ListConfiguredPlugin`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ConfigurationSid` | path | string | yes | The SID of the Flex Plugin Configuration the resource to belongs to. |
| `Flex-Metadata` | header | string |  | The Flex-Metadata HTTP request header |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## GET /v1/PluginService/Configurations/{ConfigurationSid}/Plugins/{PluginSid}

operationId: `FetchConfiguredPlugin`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ConfigurationSid` | path | string | yes | The SID of the Flex Plugin Configuration the resource to belongs to. |
| `PluginSid` | path | string | yes | The unique string that we created to identify the Flex Plugin resource. |
| `Flex-Metadata` | header | string |  | The Flex-Metadata HTTP request header |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `flex.v1.plugin_configuration.configured_plugin` |
