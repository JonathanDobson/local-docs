# Twilio - Taskrouter 1.0.0 — TaskrouterV1Workflow

## GET /v1/Workspaces/{WorkspaceSid}/Workflows/{Sid}

operationId: `FetchWorkflow`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace with the Workflow to fetch. |
| `Sid` | path | string | yes | The SID of the Workflow resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `taskrouter.v1.workspace.workflow` |

## POST /v1/Workspaces/{WorkspaceSid}/Workflows/{Sid}

operationId: `UpdateWorkflow`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace with the Workflow to update. |
| `Sid` | path | string | yes | The SID of the Workflow resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | A descriptive string that you create to describe the Workflow resource. For example, `Inbound Call Workflow` or `2014 Outbound Campaign`. |
| `AssignmentCallbackUrl` | string (uri) |  | The URL from your application that will process task assignment events. See [Handling Task Assignment Callback](https://www.twilio.com/docs/taskrouter/handle-assignment-callbacks) for more details. |
| `FallbackAssignmentCallbackUrl` | string (uri) |  | The URL that we should call when a call to the `assignment_callback_url` fails. |
| `Configuration` | string |  | A JSON string that contains the rules to apply to the Workflow. See [Configuring Workflows](https://www.twilio.com/docs/taskrouter/workflow-configuration) for more information. |
| `TaskReservationTimeout` | integer |  | How long TaskRouter will wait for a confirmation response from your application after it assigns a Task to a Worker. Can be up to `86,400` (24 hours) and the default is `120`. |
| `ReEvaluateTasks` | string |  | Whether or not to re-evaluate Tasks. The default is `false`, which means Tasks in the Workflow will not be processed through the assignment loop again. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `taskrouter.v1.workspace.workflow` |

## DELETE /v1/Workspaces/{WorkspaceSid}/Workflows/{Sid}

operationId: `DeleteWorkflow`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace with the Workflow to delete. |
| `Sid` | path | string | yes | The SID of the Workflow resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Workspaces/{WorkspaceSid}/Workflows

operationId: `ListWorkflow`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace with the Workflow to read. |
| `FriendlyName` | query | string |  | The `friendly_name` of the Workflow resources to read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Workspaces/{WorkspaceSid}/Workflows

operationId: `CreateWorkflow`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace that the new Workflow to create belongs to. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes | A descriptive string that you create to describe the Workflow resource. For example, `Inbound Call Workflow` or `2014 Outbound Campaign`. |
| `Configuration` | string | yes | A JSON string that contains the rules to apply to the Workflow. See [Configuring Workflows](https://www.twilio.com/docs/taskrouter/workflow-configuration) for more information. |
| `AssignmentCallbackUrl` | string (uri) |  | The URL from your application that will process task assignment events. See [Handling Task Assignment Callback](https://www.twilio.com/docs/taskrouter/handle-assignment-callbacks) for more details. |
| `FallbackAssignmentCallbackUrl` | string (uri) |  | The URL that we should call when a call to the `assignment_callback_url` fails. |
| `TaskReservationTimeout` | integer |  | How long TaskRouter will wait for a confirmation response from your application after it assigns a Task to a Worker. Can be up to `86,400` (24 hours) and the default is `120`. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `taskrouter.v1.workspace.workflow` |
