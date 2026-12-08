# Twilio - Flex 1.0.0 — FlexV1InsightsQuestionnairesCategory

## GET /v1/Insights/QualityManagement/Categories

operationId: `ListInsightsQuestionnairesCategory`

To get all the categories

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Authorization` | header | string |  | The Authorization HTTP request header |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Insights/QualityManagement/Categories

operationId: `CreateInsightsQuestionnairesCategory`

To create a category for Questions

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Authorization` | header | string |  | The Authorization HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Name` | string | yes | The name of this category. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `flex.v1.insights_questionnaires_category` |

## POST /v1/Insights/QualityManagement/Categories/{CategorySid}

operationId: `UpdateInsightsQuestionnairesCategory`

To update the category for Questions

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `CategorySid` | path | string | yes | The SID of the category to be updated |
| `Authorization` | header | string |  | The Authorization HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Name` | string | yes | The name of this category. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `flex.v1.insights_questionnaires_category` |

## DELETE /v1/Insights/QualityManagement/Categories/{CategorySid}

operationId: `DeleteInsightsQuestionnairesCategory`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `CategorySid` | path | string | yes | The SID of the category to be deleted |
| `Authorization` | header | string |  | The Authorization HTTP request header |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
