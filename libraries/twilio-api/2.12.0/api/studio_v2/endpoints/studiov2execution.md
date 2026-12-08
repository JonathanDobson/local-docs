# Twilio - Studio 1.0.0 — StudioV2Execution

## GET /v2/Flows/{FlowSid}/Executions

operationId: `ListExecution`

Retrieve a list of all Executions for the Flow.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `FlowSid` | path | string | yes | The SID of the Flow with the Execution resources to read. |
| `status` | query | `execution_enum_status` |  | Only show Execution resources with the given status. Can be: `active` or `ended`. |
| `DateCreatedFrom` | query | string (date-time) |  | Only show Execution resources starting on or after this [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date-time, given as `YYYY-MM-DDThh:mm:ss-hh:mm`. |
| `DateCreatedTo` | query | string (date-time) |  | Only show Execution resources starting before this [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date-time, given as `YYYY-MM-DDThh:mm:ss-hh:mm`. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v2/Flows/{FlowSid}/Executions

operationId: `CreateExecution`

Triggers a new Execution for the Flow

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `FlowSid` | path | string | yes | The SID of the Excecution's Flow. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `To` | string (phone-number) | yes | The Contact phone number to start a Studio Flow Execution, available as variable `{{contact.channel.address}}`. |
| `From` | string (phone-number) | yes | The Twilio phone number to send messages or initiate calls from during the Flow's Execution. Available as variable `{{flow.channel.address}}`. For SMS, this can also be a Messaging Service SID. |
| `Parameters` | object |  | JSON data that will be added to the Flow's context and that can be accessed as variables inside your Flow. For example, if you pass in `Parameters={"name":"Zeke"}`, a widget in your Flow can reference the variable `{{flow.data.name}}`, which returns "Zeke". Note: the JSON value must explicitly be passed as a string, not as a hash object. Depending on your particular HTTP library, you may need to add quotes or URL encode the JSON string. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `studio.v2.flow.execution` |

## GET /v2/Flows/{FlowSid}/Executions/{Sid}

operationId: `FetchExecution`

Retrieve an Execution

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `FlowSid` | path | string | yes | The SID of the Flow with the Execution resource to fetch |
| `Sid` | path | string | yes | The SID of the Execution resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `studio.v2.flow.execution` |

## POST /v2/Flows/{FlowSid}/Executions/{Sid}

operationId: `UpdateExecution`

Update the status of an Execution to `ended`.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `FlowSid` | path | string | yes | The SID of the Flow with the Execution resources to update. |
| `Sid` | path | string | yes | The SID of the Execution resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Status` | `execution_enum_status` | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `studio.v2.flow.execution` |

## DELETE /v2/Flows/{FlowSid}/Executions/{Sid}

operationId: `DeleteExecution`

Delete the Execution and all Steps relating to it.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `FlowSid` | path | string | yes | The SID of the Flow with the Execution resources to delete. |
| `Sid` | path | string | yes | The SID of the Execution resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
