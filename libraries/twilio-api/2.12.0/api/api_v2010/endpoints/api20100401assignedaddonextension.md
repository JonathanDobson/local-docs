# Twilio - Api 1.0.0 — Api20100401AssignedAddOnExtension

## GET /2010-04-01/Accounts/{AccountSid}/IncomingPhoneNumbers/{ResourceSid}/AssignedAddOns/{AssignedAddOnSid}/Extensions/{Sid}.json

operationId: `FetchIncomingPhoneNumberAssignedAddOnExtension`

Fetch an instance of an Extension for the Assigned Add-on.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the resource to fetch. |
| `ResourceSid` | path | string | yes | The SID of the Phone Number to which the Add-on is assigned. |
| `AssignedAddOnSid` | path | string | yes | The SID that uniquely identifies the assigned Add-on installation. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.incoming_phone_number.incoming_phone_number_assigned_add_on.incoming_phone_number_assigned_add_on_extension` |

## GET /2010-04-01/Accounts/{AccountSid}/IncomingPhoneNumbers/{ResourceSid}/AssignedAddOns/{AssignedAddOnSid}/Extensions.json

operationId: `ListIncomingPhoneNumberAssignedAddOnExtension`

Retrieve a list of Extensions for the Assigned Add-on.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the resources to read. |
| `ResourceSid` | path | string | yes | The SID of the Phone Number to which the Add-on is assigned. |
| `AssignedAddOnSid` | path | string | yes | The SID that uniquely identifies the assigned Add-on installation. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
