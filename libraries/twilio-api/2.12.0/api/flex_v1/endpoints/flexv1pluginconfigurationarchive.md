# Twilio - Flex 1.0.0 — FlexV1PluginConfigurationArchive

## POST /v1/PluginService/Configurations/{Sid}/Archive

operationId: `UpdatePluginConfigurationArchive`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Flex Plugin Configuration resource to archive. |
| `Flex-Metadata` | header | string |  | The Flex-Metadata HTTP request header |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `flex.v1.plugin_configuration_archive` |
