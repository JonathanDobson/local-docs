# Twilio - Flex 1.0.0 — FlexV1FlexFlow

## GET /v1/FlexFlows

operationId: `ListFlexFlow`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `FriendlyName` | query | string |  | The `friendly_name` of the Flex Flow resources to read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/FlexFlows

operationId: `CreateFlexFlow`

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes | A descriptive string that you create to describe the Flex Flow resource. |
| `ChatServiceSid` | string | yes | The SID of the chat service. |
| `ChannelType` | `flex_flow_enum_channel_type` | yes |  |
| `ContactIdentity` | string |  | The channel contact's Identity. |
| `Enabled` | boolean |  | Whether the new Flex Flow is enabled. |
| `IntegrationType` | `flex_flow_enum_integration_type` |  |  |
| `Integration.FlowSid` | string |  | The SID of the Studio Flow. Required when `integrationType` is `studio`. |
| `Integration.Url` | string (uri) |  | The URL of the external webhook. Required when `integrationType` is `external`. |
| `Integration.WorkspaceSid` | string |  | The Workspace SID for a new Task. Required when `integrationType` is `task`. |
| `Integration.WorkflowSid` | string |  | The Workflow SID for a new Task. Required when `integrationType` is `task`. |
| `Integration.Channel` | string |  | The Task Channel SID (TCXXXX) or unique name (e.g., `sms`) to use for the Task that will be created. Applicable and required when `integrationType` is `task`. The default value is `default`. |
| `Integration.Timeout` | integer |  | The Task timeout in seconds for a new Task. Default is 86,400 seconds (24 hours). Optional when `integrationType` is `task`, not applicable otherwise. |
| `Integration.Priority` | integer |  | The Task priority of a new Task. The default priority is 0. Optional when `integrationType` is `task`, not applicable otherwise. |
| `Integration.CreationOnMessage` | boolean |  | In the context of outbound messaging, defines whether to create a Task immediately (and therefore reserve the conversation to current agent), or delay Task creation until the customer sends the first response. Set to false to create immediately, true to delay Task creation. This setting is only applicable for outbound messaging. |
| `LongLived` | boolean |  | When enabled, Flex will keep the chat channel active so that it may be used for subsequent interactions with a contact identity. Defaults to `false`. |
| `JanitorEnabled` | boolean |  | When enabled, the Messaging Channel Janitor will remove active Proxy sessions if the associated Task is deleted outside of the Flex UI. Defaults to `false`. |
| `Integration.RetryCount` | integer |  | The number of times to retry the Studio Flow or webhook in case of failure. Takes integer values from 0 to 3 with the default being 3. Optional when `integrationType` is `studio` or `external`, not applicable otherwise. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `flex.v1.flex_flow` |

## GET /v1/FlexFlows/{Sid}

operationId: `FetchFlexFlow`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Flex Flow resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `flex.v1.flex_flow` |

## POST /v1/FlexFlows/{Sid}

operationId: `UpdateFlexFlow`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Flex Flow resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | A descriptive string that you create to describe the Flex Flow resource. |
| `ChatServiceSid` | string |  | The SID of the chat service. |
| `ChannelType` | `flex_flow_enum_channel_type` |  |  |
| `ContactIdentity` | string |  | The channel contact's Identity. |
| `Enabled` | boolean |  | Whether the new Flex Flow is enabled. |
| `IntegrationType` | `flex_flow_enum_integration_type` |  |  |
| `Integration.FlowSid` | string |  | The SID of the Studio Flow. Required when `integrationType` is `studio`. |
| `Integration.Url` | string (uri) |  | The URL of the external webhook. Required when `integrationType` is `external`. |
| `Integration.WorkspaceSid` | string |  | The Workspace SID for a new Task. Required when `integrationType` is `task`. |
| `Integration.WorkflowSid` | string |  | The Workflow SID for a new Task. Required when `integrationType` is `task`. |
| `Integration.Channel` | string |  | The Task Channel SID (TCXXXX) or unique name (e.g., `sms`) to use for the Task that will be created. Applicable and required when `integrationType` is `task`. The default value is `default`. |
| `Integration.Timeout` | integer |  | The Task timeout in seconds for a new Task. Default is 86,400 seconds (24 hours). Optional when `integrationType` is `task`, not applicable otherwise. |
| `Integration.Priority` | integer |  | The Task priority of a new Task. The default priority is 0. Optional when `integrationType` is `task`, not applicable otherwise. |
| `Integration.CreationOnMessage` | boolean |  | In the context of outbound messaging, defines whether to create a Task immediately (and therefore reserve the conversation to current agent), or delay Task creation until the customer sends the first response. Set to false to create immediately, true to delay Task creation. This setting is only applicable for outbound messaging. |
| `LongLived` | boolean |  | When enabled, Flex will keep the chat channel active so that it may be used for subsequent interactions with a contact identity. Defaults to `false`. |
| `JanitorEnabled` | boolean |  | When enabled, the Messaging Channel Janitor will remove active Proxy sessions if the associated Task is deleted outside of the Flex UI. Defaults to `false`. |
| `Integration.RetryCount` | integer |  | The number of times to retry the Studio Flow or webhook in case of failure. Takes integer values from 0 to 3 with the default being 3. Optional when `integrationType` is `studio` or `external`, not applicable otherwise. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `flex.v1.flex_flow` |

## DELETE /v1/FlexFlows/{Sid}

operationId: `DeleteFlexFlow`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Flex Flow resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
