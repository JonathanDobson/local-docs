# Twilio - Trunking 1.0.0 — TrunkingV1PhoneNumber

## GET /v1/Trunks/{TrunkSid}/PhoneNumbers/{Sid}

operationId: `FetchPhoneNumber`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `TrunkSid` | path | string | yes | The SID of the Trunk from which to fetch the PhoneNumber resource. |
| `Sid` | path | string | yes | The unique string that we created to identify the PhoneNumber resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `trunking.v1.trunk.phone_number` |

## DELETE /v1/Trunks/{TrunkSid}/PhoneNumbers/{Sid}

operationId: `DeletePhoneNumber`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `TrunkSid` | path | string | yes | The SID of the Trunk from which to delete the PhoneNumber resource. |
| `Sid` | path | string | yes | The unique string that we created to identify the PhoneNumber resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Trunks/{TrunkSid}/PhoneNumbers

operationId: `ListPhoneNumber`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `TrunkSid` | path | string | yes | The SID of the Trunk from which to read the PhoneNumber resources. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Trunks/{TrunkSid}/PhoneNumbers

operationId: `CreatePhoneNumber`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `TrunkSid` | path | string | yes | The SID of the Trunk to associate the phone number with. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `PhoneNumberSid` | string | yes | The SID of the [Incoming Phone Number](https://www.twilio.com/docs/phone-numbers/api/incomingphonenumber-resource) that you want to associate with the trunk. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `trunking.v1.trunk.phone_number` |
