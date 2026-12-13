# Twilio - Studio 1.0.0 — StudioV2ExecutionStep

## GET /v2/Flows/{FlowSid}/Executions/{ExecutionSid}/Steps

operationId: `ListExecutionStep`

Retrieve a list of all Steps for an Execution.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `FlowSid` | path | string | yes | The SID of the Flow with the Steps to read. |
| `ExecutionSid` | path | string | yes | The SID of the Execution with the Steps to read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## GET /v2/Flows/{FlowSid}/Executions/{ExecutionSid}/Steps/{Sid}

operationId: `FetchExecutionStep`

Retrieve a Step.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `FlowSid` | path | string | yes | The SID of the Flow with the Step to fetch. |
| `ExecutionSid` | path | string | yes | The SID of the Execution resource with the Step to fetch. |
| `Sid` | path | string | yes | The SID of the ExecutionStep resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `studio.v2.flow.execution.execution_step` |
