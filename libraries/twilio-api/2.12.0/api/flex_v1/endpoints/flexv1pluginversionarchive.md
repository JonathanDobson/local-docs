# Twilio - Flex 1.0.0 — FlexV1PluginVersionArchive

## POST /v1/PluginService/Plugins/{PluginSid}/Versions/{Sid}/Archive

operationId: `UpdatePluginVersionArchive`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PluginSid` | path | string | yes | The SID of the Flex Plugin the resource to belongs to. |
| `Sid` | path | string | yes | The SID of the Flex Plugin Version resource to archive. |
| `Flex-Metadata` | header | string |  | The Flex-Metadata HTTP request header |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `flex.v1.plugin_version_archive` |
