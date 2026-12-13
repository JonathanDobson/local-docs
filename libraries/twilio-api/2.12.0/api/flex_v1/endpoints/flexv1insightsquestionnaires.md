# Twilio - Flex 1.0.0 — FlexV1InsightsQuestionnaires

## GET /v1/Insights/QualityManagement/Questionnaires

operationId: `ListInsightsQuestionnaires`

To get all questionnaires with questions

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Authorization` | header | string |  | The Authorization HTTP request header |
| `IncludeInactive` | query | boolean |  | Flag indicating whether to include inactive questionnaires or not |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Insights/QualityManagement/Questionnaires

operationId: `CreateInsightsQuestionnaires`

To create a Questionnaire

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Authorization` | header | string |  | The Authorization HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Name` | string | yes | The name of this questionnaire |
| `Description` | string |  | The description of this questionnaire |
| `Active` | boolean |  | The flag to enable or disable questionnaire |
| `QuestionSids` | array of string |  | The list of questions sids under a questionnaire |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `flex.v1.insights_questionnaires` |

## GET /v1/Insights/QualityManagement/Questionnaires/{QuestionnaireSid}

operationId: `FetchInsightsQuestionnaires`

To get the Questionnaire Detail

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `QuestionnaireSid` | path | string | yes | The SID of the questionnaire |
| `Authorization` | header | string |  | The Authorization HTTP request header |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `flex.v1.insights_questionnaires` |

## POST /v1/Insights/QualityManagement/Questionnaires/{QuestionnaireSid}

operationId: `UpdateInsightsQuestionnaires`

To update the questionnaire

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `QuestionnaireSid` | path | string | yes | The SID of the questionnaire |
| `Authorization` | header | string |  | The Authorization HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Active` | boolean | yes | The flag to enable or disable questionnaire |
| `Name` | string |  | The name of this questionnaire |
| `Description` | string |  | The description of this questionnaire |
| `QuestionSids` | array of string |  | The list of questions sids under a questionnaire |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `flex.v1.insights_questionnaires` |

## DELETE /v1/Insights/QualityManagement/Questionnaires/{QuestionnaireSid}

operationId: `DeleteInsightsQuestionnaires`

To delete the questionnaire

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `QuestionnaireSid` | path | string | yes | The SID of the questionnaire |
| `Authorization` | header | string |  | The Authorization HTTP request header |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
