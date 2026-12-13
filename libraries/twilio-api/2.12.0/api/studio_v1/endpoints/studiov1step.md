# Twilio - Studio 1.0.0 — StudioV1Step

## GET /v1/Flows/{FlowSid}/Engagements/{EngagementSid}/Steps

operationId: `ListStep`

Retrieve a list of all Steps for an Engagement.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `FlowSid` | path | string | yes | The SID of the Flow with the Step to read. |
| `EngagementSid` | path | string | yes | The SID of the Engagement with the Step to read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## GET /v1/Flows/{FlowSid}/Engagements/{EngagementSid}/Steps/{Sid}

operationId: `FetchStep`

Retrieve a Step.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `FlowSid` | path | string | yes | The SID of the Flow with the Step to fetch. |
| `EngagementSid` | path | string | yes | The SID of the Engagement with the Step to fetch. |
| `Sid` | path | string | yes | The SID of the Step resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `studio.v1.flow.engagement.step` |
