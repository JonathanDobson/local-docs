# Twilio - Messaging 1.0.0 — MessagingV1AlphaSender

## GET /v1/Services/{ServiceSid}/AlphaSenders

operationId: `ListAlphaSender`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to read the resources from. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services/{ServiceSid}/AlphaSenders

operationId: `CreateAlphaSender`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to create the resource under. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `AlphaSender` | string | yes | The Alphanumeric Sender ID string. Can be up to 11 characters long. Valid characters are A-Z, a-z, 0-9, space, hyphen `-`, plus `+`, underscore `_` and ampersand `&`. This value cannot contain only numbers. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `messaging.v1.service.alpha_sender` |

## GET /v1/Services/{ServiceSid}/AlphaSenders/{Sid}

operationId: `FetchAlphaSender`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to fetch the resource from. |
| `Sid` | path | string | yes | The SID of the AlphaSender resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `messaging.v1.service.alpha_sender` |

## DELETE /v1/Services/{ServiceSid}/AlphaSenders/{Sid}

operationId: `DeleteAlphaSender`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to delete the resource from. |
| `Sid` | path | string | yes | The SID of the AlphaSender resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
