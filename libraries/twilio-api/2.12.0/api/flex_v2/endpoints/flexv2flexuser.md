# Twilio - Flex 1.0.0 — FlexV2FlexUser

## GET /v2/Instances/{InstanceSid}/Users/{FlexUserSid}

operationId: `FetchFlexUser`

Fetch flex user for the given flex user sid

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `InstanceSid` | path | string | yes | The unique ID created by Twilio to identify a Flex instance. |
| `FlexUserSid` | path | string | yes | The unique id for the flex user to be retrieved. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `flex.v2.flex_user` |

## POST /v2/Instances/{InstanceSid}/Users/{FlexUserSid}

operationId: `UpdateFlexUser`

Update flex user for the given flex user sid

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `InstanceSid` | path | string | yes | The unique ID created by Twilio to identify a Flex instance. |
| `FlexUserSid` | path | string | yes | The unique id for the flex user. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Email` | string |  | Email of the User. |
| `UserSid` | string |  | The unique SID identifier of the Twilio Unified User. |
| `Locale` | string |  | The locale preference of the user. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `flex.v2.flex_user` |
