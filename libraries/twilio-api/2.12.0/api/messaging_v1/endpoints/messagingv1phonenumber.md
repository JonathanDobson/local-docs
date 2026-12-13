# Twilio - Messaging 1.0.0 — MessagingV1PhoneNumber

## GET /v1/Services/{ServiceSid}/PhoneNumbers

operationId: `ListPhoneNumber`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to read the resources from. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services/{ServiceSid}/PhoneNumbers

operationId: `CreatePhoneNumber`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to create the resource under. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `PhoneNumberSid` | string | yes | The SID of the Phone Number being added to the Service. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `messaging.v1.service.phone_number` |
| 200 | OK | `messaging.v1.service.phone_number` |

## GET /v1/Services/{ServiceSid}/PhoneNumbers/{Sid}

operationId: `FetchPhoneNumber`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to fetch the resource from. |
| `Sid` | path | string | yes | The SID of the PhoneNumber resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `messaging.v1.service.phone_number` |

## DELETE /v1/Services/{ServiceSid}/PhoneNumbers/{Sid}

operationId: `DeletePhoneNumber`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to delete the resource from. |
| `Sid` | path | string | yes | The SID of the PhoneNumber resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
