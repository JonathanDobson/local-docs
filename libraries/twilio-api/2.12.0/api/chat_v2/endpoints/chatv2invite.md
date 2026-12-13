# Twilio - Chat 1.0.0 — ChatV2Invite

## GET /v2/Services/{ServiceSid}/Channels/{ChannelSid}/Invites/{Sid}

operationId: `FetchInvite`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to fetch the Invite resource from. |
| `ChannelSid` | path | string | yes | The SID of the [Channel](https://www.twilio.com/docs/chat/channels) the Invite resource to fetch belongs to. This value can be the Channel resource's `sid` or `unique_name`. |
| `Sid` | path | string | yes | The SID of the Invite resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `chat.v2.service.channel.invite` |

## DELETE /v2/Services/{ServiceSid}/Channels/{ChannelSid}/Invites/{Sid}

operationId: `DeleteInvite`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to delete the Invite resource from. |
| `ChannelSid` | path | string | yes | The SID of the [Channel](https://www.twilio.com/docs/chat/channels) the Invite resource to delete belongs to. This value can be the Channel resource's `sid` or `unique_name`. |
| `Sid` | path | string | yes | The SID of the Invite resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v2/Services/{ServiceSid}/Channels/{ChannelSid}/Invites

operationId: `ListInvite`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to read the Invite resources from. |
| `ChannelSid` | path | string | yes | The SID of the [Channel](https://www.twilio.com/docs/chat/channels) the Invite resources to read belong to. This value can be the Channel resource's `sid` or `unique_name`. |
| `Identity` | query | array of string |  | The [User](https://www.twilio.com/docs/chat/rest/user-resource)'s `identity` value of the resources to read. See [access tokens](https://www.twilio.com/docs/chat/create-tokens) for more details. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 100. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v2/Services/{ServiceSid}/Channels/{ChannelSid}/Invites

operationId: `CreateInvite`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to create the Invite resource under. |
| `ChannelSid` | path | string | yes | The SID of the [Channel](https://www.twilio.com/docs/chat/channels) the new Invite resource belongs to. This value can be the Channel resource's `sid` or `unique_name`. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Identity` | string | yes | The `identity` value that uniquely identifies the new resource's [User](https://www.twilio.com/docs/chat/rest/user-resource) within the [Service](https://www.twilio.com/docs/chat/rest/service-resource). See [access tokens](https://www.twilio.com/docs/chat/create-tokens) for more info. |
| `RoleSid` | string |  | The SID of the [Role](https://www.twilio.com/docs/chat/rest/role-resource) assigned to the new member. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `chat.v2.service.channel.invite` |
