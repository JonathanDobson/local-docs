# Twilio - Flex 1.0.0 — FlexV1PluginArchive

## POST /v1/PluginService/Plugins/{Sid}/Archive

operationId: `UpdatePluginArchive`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Flex Plugin resource to archive. |
| `Flex-Metadata` | header | string |  | The Flex-Metadata HTTP request header |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `flex.v1.plugin_archive` |
