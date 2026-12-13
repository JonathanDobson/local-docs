# Twilio - Flex 1.0.0 — FlexV1Assessments

## GET /v1/Insights/QualityManagement/Assessments

operationId: `ListInsightsAssessments`

Get assessments done for a conversation by logged in user

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Authorization` | header | string |  | The Authorization HTTP request header |
| `SegmentId` | query | string |  | The id of the segment. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Insights/QualityManagement/Assessments

operationId: `CreateInsightsAssessments`

Add assessments against conversation to dynamo db. Used in assessments screen by user. Users can select the questionnaire and pick up answers for each and every question.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Authorization` | header | string |  | The Authorization HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `CategorySid` | string | yes | The SID of the category |
| `CategoryName` | string | yes | The name of the category |
| `SegmentId` | string | yes | Segment Id of the conversation |
| `AgentId` | string | yes | The id of the Agent |
| `Offset` | number | yes | The offset of the conversation. |
| `MetricId` | string | yes | The question SID selected for assessment |
| `MetricName` | string | yes | The question name of the assessment |
| `AnswerText` | string | yes | The answer text selected by user |
| `AnswerId` | string | yes | The id of the answer selected by user |
| `QuestionnaireSid` | string | yes | Questionnaire SID of the associated question |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `flex.v1.insights_assessments` |

## POST /v1/Insights/QualityManagement/Assessments/{AssessmentSid}

operationId: `UpdateInsightsAssessments`

Update a specific Assessment assessed earlier

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AssessmentSid` | path | string | yes | The SID of the assessment to be modified |
| `Authorization` | header | string |  | The Authorization HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Offset` | number | yes | The offset of the conversation |
| `AnswerText` | string | yes | The answer text selected by user |
| `AnswerId` | string | yes | The id of the answer selected by user |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `flex.v1.insights_assessments` |
