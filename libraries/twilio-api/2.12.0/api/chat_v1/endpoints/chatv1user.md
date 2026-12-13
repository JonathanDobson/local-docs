# Twilio - Chat 1.0.0 — ChatV1User

## GET /v1/Services/{ServiceSid}/Users/{Sid}

operationId: `FetchUser`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/api/chat/rest/services) to fetch the resource from. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the User resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `chat.v1.service.user` |

## POST /v1/Services/{ServiceSid}/Users/{Sid}

operationId: `UpdateUser`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/api/chat/rest/services) to update the resource from. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the User resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `RoleSid` | string |  | The SID of the [Role](https://www.twilio.com/docs/api/chat/rest/roles) assigned to this user. |
| `Attributes` | string |  | A valid JSON string that contains application-specific data. |
| `FriendlyName` | string |  | A descriptive string that you create to describe the resource. It is often used for display purposes. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `chat.v1.service.user` |

## DELETE /v1/Services/{ServiceSid}/Users/{Sid}

operationId: `DeleteUser`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/api/chat/rest/services) to delete the resource from. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the User resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Services/{ServiceSid}/Users

operationId: `ListUser`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/api/chat/rest/services) to read the resources from. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services/{ServiceSid}/Users

operationId: `CreateUser`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/api/chat/rest/services) to create the resource under. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Identity` | string | yes | The `identity` value that uniquely identifies the new resource's [User](https://www.twilio.com/docs/api/chat/rest/v1/user) within the [Service](https://www.twilio.com/docs/api/chat/rest/v1/service). This value is often a username or email address. See the Identity documentation for more details. |
| `RoleSid` | string |  | The SID of the [Role](https://www.twilio.com/docs/api/chat/rest/roles) assigned to the new User. |
| `Attributes` | string |  | A valid JSON string that contains application-specific data. |
| `FriendlyName` | string |  | A descriptive string that you create to describe the new resource. This value is often used for display purposes. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `chat.v1.service.user` |
