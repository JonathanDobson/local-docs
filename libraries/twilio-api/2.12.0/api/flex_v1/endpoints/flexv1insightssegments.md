# Twilio - Flex 1.0.0 — FlexV1InsightsSegments

## GET /v1/Insights/Segments

operationId: `ListInsightsSegments`

To get segments for given reservation Ids

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Authorization` | header | string |  | The Authorization HTTP request header |
| `SegmentId` | query | string |  | To unique id of the segment |
| `ReservationId` | query | array of string |  | The list of reservation Ids |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
