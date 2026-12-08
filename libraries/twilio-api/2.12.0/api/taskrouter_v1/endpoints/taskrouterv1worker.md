# Twilio - Taskrouter 1.0.0 — TaskrouterV1Worker

## GET /v1/Workspaces/{WorkspaceSid}/Workers

operationId: `ListWorker`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace with the Workers to read. |
| `ActivityName` | query | string |  | The `activity_name` of the Worker resources to read. |
| `ActivitySid` | query | string |  | The `activity_sid` of the Worker resources to read. |
| `Available` | query | string |  | Whether to return only Worker resources that are available or unavailable. Can be `true`, `1`, or `yes` to return Worker resources that are available, and `false`, or any value returns the Worker resources that are not available. |
| `FriendlyName` | query | string |  | The `friendly_name` of the Worker resources to read. |
| `TargetWorkersExpression` | query | string |  | Filter by Workers that would match an expression. In addition to fields in the workers' attributes, the expression can include the following worker fields: `sid`, `friendly_name`, `activity_sid`, or `activity_name` |
| `TaskQueueName` | query | string |  | The `friendly_name` of the TaskQueue that the Workers to read are eligible for. |
| `TaskQueueSid` | query | string |  | The SID of the TaskQueue that the Workers to read are eligible for. |
| `Ordering` | query | string |  | Sorting parameter for Workers |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Workspaces/{WorkspaceSid}/Workers

operationId: `CreateWorker`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace that the new Worker belongs to. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes | A descriptive string that you create to describe the new Worker. It can be up to 64 characters long. |
| `ActivitySid` | string |  | The SID of a valid Activity that will describe the new Worker's initial state. See [Activities](https://www.twilio.com/docs/taskrouter/api/activity) for more information. If not provided, the new Worker's initial state is the `default_activity_sid` configured on the Workspace. |
| `Attributes` | string |  | A valid JSON string that describes the new Worker. For example: `{ "email": "Bob@example.com", "phone": "+5095551234" }`. This data is passed to the `assignment_callback_url` when TaskRouter assigns a Task to the Worker. Defaults to {}. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `taskrouter.v1.workspace.worker` |

## GET /v1/Workspaces/{WorkspaceSid}/Workers/{Sid}

operationId: `FetchWorker`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace with the Worker to fetch. |
| `Sid` | path | string | yes | The SID of the Worker resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `taskrouter.v1.workspace.worker` |

## POST /v1/Workspaces/{WorkspaceSid}/Workers/{Sid}

operationId: `UpdateWorker`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace with the Worker to update. |
| `Sid` | path | string | yes | The SID of the Worker resource to update. |
| `If-Match` | header | string |  | The If-Match HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `ActivitySid` | string |  | The SID of a valid Activity that will describe the Worker's initial state. See [Activities](https://www.twilio.com/docs/taskrouter/api/activity) for more information. |
| `Attributes` | string |  | The JSON string that describes the Worker. For example: `{ "email": "Bob@example.com", "phone": "+5095551234" }`. This data is passed to the `assignment_callback_url` when TaskRouter assigns a Task to the Worker. Defaults to {}. |
| `FriendlyName` | string |  | A descriptive string that you create to describe the Worker. It can be up to 64 characters long. |
| `RejectPendingReservations` | boolean |  | Whether to reject the Worker's pending reservations. This option is only valid if the Worker's new [Activity](https://www.twilio.com/docs/taskrouter/api/activity) resource has its `availability` property set to `False`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `taskrouter.v1.workspace.worker` |

## DELETE /v1/Workspaces/{WorkspaceSid}/Workers/{Sid}

operationId: `DeleteWorker`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace with the Worker to delete. |
| `Sid` | path | string | yes | The SID of the Worker resource to delete. |
| `If-Match` | header | string |  | The If-Match HTTP request header |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
