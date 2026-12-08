# Twilio - Api 1.0.0 — Api20100401Address

## GET /2010-04-01/Accounts/{AccountSid}/Addresses.json

operationId: `ListAddress`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that is responsible for the Address resource to read. |
| `CustomerName` | query | string |  | The `customer_name` of the Address resources to read. |
| `FriendlyName` | query | string |  | The string that identifies the Address resources to read. |
| `EmergencyEnabled` | query | boolean |  | Whether the address can be associated to a number for emergency calling. |
| `IsoCountry` | query | string (iso-country-code) |  | The ISO country code of the Address resources to read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /2010-04-01/Accounts/{AccountSid}/Addresses.json

operationId: `CreateAddress`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that will be responsible for the new Address resource. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `CustomerName` | string | yes | The name to associate with the new address. |
| `Street` | string | yes | The number and street address of the new address. |
| `City` | string | yes | The city of the new address. |
| `Region` | string | yes | The state or region of the new address. |
| `PostalCode` | string | yes | The postal code of the new address. |
| `IsoCountry` | string (iso-country-code) | yes | The ISO country code of the new address. |
| `FriendlyName` | string |  | A descriptive string that you create to describe the new address. It can be up to 64 characters long for Regulatory Compliance addresses and 32 characters long for Emergency addresses. |
| `EmergencyEnabled` | boolean |  | Whether to enable emergency calling on the new address. Can be: `true` or `false`. |
| `AutoCorrectAddress` | boolean |  | Whether we should automatically correct the address. Can be: `true` or `false` and the default is `true`. If empty or `true`, we will correct the address you provide if necessary. If `false`, we won't alter the address you provide. |
| `StreetSecondary` | string |  | The additional number and street address of the address. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `api.v2010.account.address` |

## GET /2010-04-01/Accounts/{AccountSid}/Addresses/{Sid}.json

operationId: `FetchAddress`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that is responsible for the Address resource to fetch. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Address resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.address` |

## POST /2010-04-01/Accounts/{AccountSid}/Addresses/{Sid}.json

operationId: `UpdateAddress`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that is responsible for the Address resource to update. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Address resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | A descriptive string that you create to describe the new address. It can be up to 64 characters long for Regulatory Compliance addresses and 32 characters long for Emergency addresses. |
| `CustomerName` | string |  | The name to associate with the address. |
| `Street` | string |  | The number and street address of the address. |
| `City` | string |  | The city of the address. |
| `Region` | string |  | The state or region of the address. |
| `PostalCode` | string |  | The postal code of the address. |
| `EmergencyEnabled` | boolean |  | Whether to enable emergency calling on the address. Can be: `true` or `false`. |
| `AutoCorrectAddress` | boolean |  | Whether we should automatically correct the address. Can be: `true` or `false` and the default is `true`. If empty or `true`, we will correct the address you provide if necessary. If `false`, we won't alter the address you provide. |
| `StreetSecondary` | string |  | The additional number and street address of the address. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.address` |

## DELETE /2010-04-01/Accounts/{AccountSid}/Addresses/{Sid}.json

operationId: `DeleteAddress`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that is responsible for the Address resource to delete. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Address resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
