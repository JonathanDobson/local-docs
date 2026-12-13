# Twilio - Frontline 1.0.0 — FrontlineV1User

## GET /v1/Users/{Sid}

operationId: `FetchUser`

Fetch a frontline user

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the User resource to fetch. This value can be either the `sid` or the `identity` of the User resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `frontline.v1.user` |

## POST /v1/Users/{Sid}

operationId: `UpdateUser`

Update an existing frontline user

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the User resource to update. This value can be either the `sid` or the `identity` of the User resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | The string that you assigned to describe the User. |
| `Avatar` | string |  | The avatar URL which will be shown in Frontline application. |
| `State` | `user_enum_state_type` |  |  |
| `IsAvailable` | boolean |  | Whether the User is available for new conversations. Set to `false` to prevent User from receiving new inbound conversations if you are using [Pool Routing](https://www.twilio.com/docs/frontline/handle-incoming-conversations#3-pool-routing). |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `frontline.v1.user` |
