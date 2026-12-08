# Twilio - Content 1.1.0 — Contentv1ApprovalFetch

## GET /v1/Content/{Sid}/ApprovalRequests

operationId: `FetchApprovalFetch`

Fetch Approval Status

Fetch a Content resource's approval status by its unique Content Sid

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Content resource whose approval information to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `content.v1.content.approval_fetch` |
