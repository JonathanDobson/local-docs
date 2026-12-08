# Twilio - Messaging 1.0.0 — MessagingV1ChannelSender

## GET /v1/Services/{MessagingServiceSid}/ChannelSenders

operationId: `ListChannelSender`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `MessagingServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to read the resources from. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services/{MessagingServiceSid}/ChannelSenders

operationId: `CreateChannelSender`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `MessagingServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to create the resource under. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Sid` | string | yes | The SID of the Channel Sender being added to the Service. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `messaging.v1.service.channel_sender` |

## GET /v1/Services/{MessagingServiceSid}/ChannelSenders/{Sid}

operationId: `FetchChannelSender`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `MessagingServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to fetch the resource from. |
| `Sid` | path | string | yes | The SID of the ChannelSender resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `messaging.v1.service.channel_sender` |

## DELETE /v1/Services/{MessagingServiceSid}/ChannelSenders/{Sid}

operationId: `DeleteChannelSender`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `MessagingServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to delete the resource from. |
| `Sid` | path | string | yes | The SID of the Channel Sender resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
