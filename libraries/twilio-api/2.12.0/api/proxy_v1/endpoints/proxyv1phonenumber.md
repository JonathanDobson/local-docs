# Twilio - Proxy 1.0.0 — ProxyV1PhoneNumber

## GET /v1/Services/{ServiceSid}/PhoneNumbers

operationId: `ListPhoneNumber`

Retrieve a list of all Phone Numbers in the Proxy Number Pool for a Service. A maximum of 100 records will be returned per page.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the parent [Service](https://www.twilio.com/docs/proxy/api/service) of the PhoneNumber resources to read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services/{ServiceSid}/PhoneNumbers

operationId: `CreatePhoneNumber`

Add a Phone Number to a Service's Proxy Number Pool.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID parent [Service](https://www.twilio.com/docs/proxy/api/service) resource of the new PhoneNumber resource. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Sid` | string |  | The SID of a Twilio [IncomingPhoneNumber](https://www.twilio.com/docs/phone-numbers/api/incomingphonenumber-resource) resource that represents the Twilio Number you would like to assign to your Proxy Service. |
| `PhoneNumber` | string (phone-number) |  | The phone number in [E.164](https://www.twilio.com/docs/glossary/what-e164) format. E.164 phone numbers consist of a + followed by the country code and subscriber number without punctuation characters. For example, +14155551234. |
| `IsReserved` | boolean |  | Whether the new phone number should be reserved and not be assigned to a participant using proxy pool logic. See [Reserved Phone Numbers](https://www.twilio.com/docs/proxy/reserved-phone-numbers) for more information. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `proxy.v1.service.phone_number` |

## GET /v1/Services/{ServiceSid}/PhoneNumbers/{Sid}

operationId: `FetchPhoneNumber`

Fetch a specific Phone Number.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the parent [Service](https://www.twilio.com/docs/proxy/api/service) of the PhoneNumber resource to fetch. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the PhoneNumber resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `proxy.v1.service.phone_number` |

## POST /v1/Services/{ServiceSid}/PhoneNumbers/{Sid}

operationId: `UpdatePhoneNumber`

Update a specific Proxy Number.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the parent [Service](https://www.twilio.com/docs/proxy/api/service) of the PhoneNumber resource to update. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the PhoneNumber resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `IsReserved` | boolean |  | Whether the phone number should be reserved and not be assigned to a participant using proxy pool logic. See [Reserved Phone Numbers](https://www.twilio.com/docs/proxy/reserved-phone-numbers) for more information. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `proxy.v1.service.phone_number` |

## DELETE /v1/Services/{ServiceSid}/PhoneNumbers/{Sid}

operationId: `DeletePhoneNumber`

Delete a specific Phone Number from a Service.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the parent [Service](https://www.twilio.com/docs/proxy/api/service) of the PhoneNumber resource to delete. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the PhoneNumber resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
