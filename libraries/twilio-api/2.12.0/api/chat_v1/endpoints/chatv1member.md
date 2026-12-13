# Twilio - Chat 1.0.0 — ChatV1Member

## GET /v1/Services/{ServiceSid}/Channels/{ChannelSid}/Members/{Sid}

operationId: `FetchMember`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/api/chat/rest/services) to fetch the resource from. |
| `ChannelSid` | path | string | yes | The unique ID of the [Channel](https://www.twilio.com/docs/api/chat/rest/channels) the member to fetch belongs to. Can be the Channel resource's `sid` or `unique_name` value. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Member resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `chat.v1.service.channel.member` |

## POST /v1/Services/{ServiceSid}/Channels/{ChannelSid}/Members/{Sid}

operationId: `UpdateMember`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/api/chat/rest/services) to update the resource from. |
| `ChannelSid` | path | string | yes | The unique ID of the [Channel](https://www.twilio.com/docs/api/chat/rest/channels) the member to update belongs to. Can be the Channel resource's `sid` or `unique_name`. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Member resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `RoleSid` | string |  | The SID of the [Role](https://www.twilio.com/docs/api/chat/rest/roles) to assign to the member. The default roles are those specified on the [Service](https://www.twilio.com/docs/chat/api/services). |
| `LastConsumedMessageIndex` | integer |  | The index of the last [Message](https://www.twilio.com/docs/api/chat/rest/messages) that the Member has read within the [Channel](https://www.twilio.com/docs/api/chat/rest/channels). |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `chat.v1.service.channel.member` |

## DELETE /v1/Services/{ServiceSid}/Channels/{ChannelSid}/Members/{Sid}

operationId: `DeleteMember`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/api/chat/rest/services) to delete the resource from. |
| `ChannelSid` | path | string | yes | The unique ID of the [Channel](https://www.twilio.com/docs/api/chat/rest/channels) the message belongs to. Can be the Channel's `sid` or `unique_name`. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Member resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Services/{ServiceSid}/Channels/{ChannelSid}/Members

operationId: `ListMember`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/api/chat/rest/services) to read the resources from. |
| `ChannelSid` | path | string | yes | The unique ID of the [Channel](https://www.twilio.com/docs/api/chat/rest/channels) the members to read belong to. Can be the Channel resource's `sid` or `unique_name` value. |
| `Identity` | query | array of string |  | The [User](https://www.twilio.com/docs/api/chat/rest/v1/user)'s `identity` value of the resources to read. See [access tokens](https://www.twilio.com/docs/api/chat/guides/create-tokens) for more details. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services/{ServiceSid}/Channels/{ChannelSid}/Members

operationId: `CreateMember`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/api/chat/rest/services) to create the resource under. |
| `ChannelSid` | path | string | yes | The unique ID of the [Channel](https://www.twilio.com/docs/api/chat/rest/channels) the new member belongs to. Can be the Channel resource's `sid` or `unique_name`. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Identity` | string | yes | The `identity` value that uniquely identifies the new resource's [User](https://www.twilio.com/docs/api/chat/rest/v1/user) within the [Service](https://www.twilio.com/docs/api/chat/rest/services). See [access tokens](https://www.twilio.com/docs/api/chat/guides/create-tokens) for more details. |
| `RoleSid` | string |  | The SID of the [Role](https://www.twilio.com/docs/api/chat/rest/roles) to assign to the member. The default roles are those specified on the [Service](https://www.twilio.com/docs/chat/api/services). |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `chat.v1.service.channel.member` |
