# Twilio - Studio 1.0.0 — StudioV2FlowTestUser

## GET /v2/Flows/{Sid}/TestUsers

operationId: `FetchTestUser`

Fetch flow test users

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | Unique identifier of the flow. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `studio.v2.flow.test_user` |

## POST /v2/Flows/{Sid}/TestUsers

operationId: `UpdateTestUser`

Update flow test users

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | Unique identifier of the flow. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `TestUsers` | array of string | yes | List of test user identities that can test draft versions of the flow. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `studio.v2.flow.test_user` |
