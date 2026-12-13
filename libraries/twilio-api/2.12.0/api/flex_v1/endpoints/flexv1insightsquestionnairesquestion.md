# Twilio - Flex 1.0.0 — FlexV1InsightsQuestionnairesQuestion

## GET /v1/Insights/QualityManagement/Questions

operationId: `ListInsightsQuestionnairesQuestion`

To get all the question for the given categories

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Authorization` | header | string |  | The Authorization HTTP request header |
| `CategorySid` | query | array of string |  | The list of category SIDs |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Insights/QualityManagement/Questions

operationId: `CreateInsightsQuestionnairesQuestion`

To create a question for a Category

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Authorization` | header | string |  | The Authorization HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `CategorySid` | string | yes | The SID of the category |
| `Question` | string | yes | The question. |
| `AnswerSetId` | string | yes | The answer_set for the question. |
| `AllowNa` | boolean | yes | The flag to enable for disable NA for answer. |
| `Description` | string |  | The description for the question. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `flex.v1.insights_questionnaires_question` |

## POST /v1/Insights/QualityManagement/Questions/{QuestionSid}

operationId: `UpdateInsightsQuestionnairesQuestion`

To update the question

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `QuestionSid` | path | string | yes | The SID of the question |
| `Authorization` | header | string |  | The Authorization HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `AllowNa` | boolean | yes | The flag to enable for disable NA for answer. |
| `CategorySid` | string |  | The SID of the category |
| `Question` | string |  | The question. |
| `Description` | string |  | The description for the question. |
| `AnswerSetId` | string |  | The answer_set for the question. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `flex.v1.insights_questionnaires_question` |

## DELETE /v1/Insights/QualityManagement/Questions/{QuestionSid}

operationId: `DeleteInsightsQuestionnairesQuestion`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `QuestionSid` | path | string | yes | The SID of the question |
| `Authorization` | header | string |  | The Authorization HTTP request header |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
