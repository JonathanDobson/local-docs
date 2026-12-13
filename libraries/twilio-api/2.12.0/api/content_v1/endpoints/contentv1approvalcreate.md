# Twilio - Content 1.1.0 — Contentv1ApprovalCreate

## POST /v1/Content/{ContentSid}/ApprovalRequests/whatsapp

operationId: `CreateApprovalCreate`

Create Content Approval Request

Create a ContentApprovalRequest for a content item

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ContentSid` | path | string | yes |  |

Request body (application/json): `ContentApprovalRequest`

| Response | Description | Body |
|---|---|---|
| 201 | Created | `content.v1.content.approval_create` |

## PATCH /v1/Content/{ContentSid}/ApprovalRequests/whatsapp

operationId: `UpdateApprovalCreate`

Update Content Approval Request

Update the optimization spec (bid amount) of a ContentApprovalRequest for a content item

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ContentSid` | path | string | yes |  |

Request body (application/json): `ContentApprovalUpdateRequest`

| Response | Description | Body |
|---|---|---|
| 200 | OK | `content.v1.content.approval_create` |
