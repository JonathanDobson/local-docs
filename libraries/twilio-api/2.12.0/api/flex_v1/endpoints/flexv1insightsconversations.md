# Twilio - Flex 1.0.0 — FlexV1InsightsConversations

## GET /v1/Insights/Conversations

operationId: `ListInsightsConversations`

To get conversation with segment id

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Authorization` | header | string |  | The Authorization HTTP request header |
| `SegmentId` | query | string |  | Unique Id of the segment for which conversation details needs to be fetched |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
