# Twilio - Content 1.1.0 — Contentv1ContentAndApprovals

## GET /v1/ContentAndApprovals

operationId: `ListContentAndApprovals`

List Content Approvals

Retrieve a list of Contents with approval statuses belonging to the account used to make the request

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
