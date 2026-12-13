# Twilio - Api 1.0.0 — Api20100401AssignedAddOn

## GET /2010-04-01/Accounts/{AccountSid}/IncomingPhoneNumbers/{ResourceSid}/AssignedAddOns/{Sid}.json

operationId: `FetchIncomingPhoneNumberAssignedAddOn`

Fetch an instance of an Add-on installation currently assigned to this Number.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the resource to fetch. |
| `ResourceSid` | path | string | yes | The SID of the Phone Number to which the Add-on is assigned. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.incoming_phone_number.incoming_phone_number_assigned_add_on` |

## DELETE /2010-04-01/Accounts/{AccountSid}/IncomingPhoneNumbers/{ResourceSid}/AssignedAddOns/{Sid}.json

operationId: `DeleteIncomingPhoneNumberAssignedAddOn`

Remove the assignment of an Add-on installation from the Number specified.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the resources to delete. |
| `ResourceSid` | path | string | yes | The SID of the Phone Number to which the Add-on is assigned. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /2010-04-01/Accounts/{AccountSid}/IncomingPhoneNumbers/{ResourceSid}/AssignedAddOns.json

operationId: `ListIncomingPhoneNumberAssignedAddOn`

Retrieve a list of Add-on installations currently assigned to this Number.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the resources to read. |
| `ResourceSid` | path | string | yes | The SID of the Phone Number to which the Add-on is assigned. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /2010-04-01/Accounts/{AccountSid}/IncomingPhoneNumbers/{ResourceSid}/AssignedAddOns.json

operationId: `CreateIncomingPhoneNumberAssignedAddOn`

Assign an Add-on installation to the Number specified.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that will create the resource. |
| `ResourceSid` | path | string | yes | The SID of the Phone Number to assign the Add-on. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `InstalledAddOnSid` | string | yes | The SID that identifies the Add-on installation. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `api.v2010.account.incoming_phone_number.incoming_phone_number_assigned_add_on` |
