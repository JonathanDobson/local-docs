# Twilio - Chat 1.0.0 — ChatV1Invite

## GET /v1/Services/{ServiceSid}/Channels/{ChannelSid}/Invites/{Sid}

operationId: `FetchInvite`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/api/chat/rest/services) to fetch the resource from. |
| `ChannelSid` | path | string | yes | The SID of the [Channel](https://www.twilio.com/docs/api/chat/rest/channels) the resource to fetch belongs to. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Invite resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `chat.v1.service.channel.invite` |

## DELETE /v1/Services/{ServiceSid}/Channels/{ChannelSid}/Invites/{Sid}

operationId: `DeleteInvite`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/api/chat/rest/services) to delete the resource from. |
| `ChannelSid` | path | string | yes | The SID of the [Channel](https://www.twilio.com/docs/api/chat/rest/channels) the resource to delete belongs to. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Invite resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Services/{ServiceSid}/Channels/{ChannelSid}/Invites

operationId: `ListInvite`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/api/chat/rest/services) to read the resources from. |
| `ChannelSid` | path | string | yes | The SID of the [Channel](https://www.twilio.com/docs/api/chat/rest/channels) the resources to read belong to. |
| `Identity` | query | array of string |  | The [User](https://www.twilio.com/docs/api/chat/rest/v1/user)'s `identity` value of the resources to read. See [access tokens](https://www.twilio.com/docs/api/chat/guides/create-tokens) for more details. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services/{ServiceSid}/Channels/{ChannelSid}/Invites

operationId: `CreateInvite`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/api/chat/rest/services) to create the resource under. |
| `ChannelSid` | path | string | yes | The SID of the [Channel](https://www.twilio.com/docs/api/chat/rest/channels) the new resource belongs to. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Identity` | string | yes | The `identity` value that uniquely identifies the new resource's [User](https://www.twilio.com/docs/api/chat/rest/v1/user) within the [Service](https://www.twilio.com/docs/api/chat/rest/v1/service). See [access tokens](https://www.twilio.com/docs/api/chat/guides/create-tokens) for more info. |
| `RoleSid` | string |  | The SID of the [Role](https://www.twilio.com/docs/api/chat/rest/roles) assigned to the new member. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `chat.v1.service.channel.invite` |
