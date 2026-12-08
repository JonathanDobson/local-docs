# Twilio - Flex 1.0.0 — FlexV1InsightsAssessmentsComment

## GET /v1/Insights/QualityManagement/Assessments/Comments

operationId: `ListInsightsAssessmentsComment`

To create a comment assessment for a conversation

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Authorization` | header | string |  | The Authorization HTTP request header |
| `SegmentId` | query | string |  | The id of the segment. |
| `AgentId` | query | string |  | The id of the agent. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Insights/QualityManagement/Assessments/Comments

operationId: `CreateInsightsAssessmentsComment`

To create a comment assessment for a conversation

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Authorization` | header | string |  | The Authorization HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `CategoryId` | string | yes | The ID of the category |
| `CategoryName` | string | yes | The name of the category |
| `Comment` | string | yes | The Assessment comment. |
| `SegmentId` | string | yes | The id of the segment. |
| `AgentId` | string | yes | The id of the agent. |
| `Offset` | number | yes | The offset |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `flex.v1.insights_assessments_comment` |
