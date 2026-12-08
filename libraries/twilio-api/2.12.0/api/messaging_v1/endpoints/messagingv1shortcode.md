# Twilio - Messaging 1.0.0 — MessagingV1ShortCode

## GET /v1/Services/{ServiceSid}/ShortCodes

operationId: `ListShortCode`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to read the resources from. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services/{ServiceSid}/ShortCodes

operationId: `CreateShortCode`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to create the resource under. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `ShortCodeSid` | string | yes | The SID of the ShortCode resource being added to the Service. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `messaging.v1.service.short_code` |
| 200 | OK | `messaging.v1.service.short_code` |

## GET /v1/Services/{ServiceSid}/ShortCodes/{Sid}

operationId: `FetchShortCode`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to fetch the resource from. |
| `Sid` | path | string | yes | The SID of the ShortCode resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `messaging.v1.service.short_code` |

## DELETE /v1/Services/{ServiceSid}/ShortCodes/{Sid}

operationId: `DeleteShortCode`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to delete the resource from. |
| `Sid` | path | string | yes | The SID of the ShortCode resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
