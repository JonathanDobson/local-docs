# Twilio - Numbers 1.0.0 — NumbersV2Regulation

## GET /v2/RegulatoryCompliance/Regulations

operationId: `ListRegulation`

Retrieve a list of all Regulations.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `EndUserType` | query | `regulation_enum_end_user_type` |  | The type of End User the regulation requires - can be `individual` or `business`. |
| `IsoCountry` | query | string |  | The ISO country code of the phone number's country. |
| `NumberType` | query | string |  | The type of phone number that the regulatory requiremnt is restricting. |
| `IncludeConstraints` | query | boolean |  | A boolean parameter indicating whether to include constraints or not for supporting end user, documents and their fields |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## GET /v2/RegulatoryCompliance/Regulations/{Sid}

operationId: `FetchRegulation`

Fetch specific Regulation Instance.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The unique string that identifies the Regulation resource. |
| `IncludeConstraints` | query | boolean |  | A boolean parameter indicating whether to include constraints or not for supporting end user, documents and their fields |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `numbers.v2.regulatory_compliance.regulation` |
