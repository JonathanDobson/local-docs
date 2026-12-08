# Twilio - Numbers 1.0.0 — NumbersV2Bundle

## GET /v2/RegulatoryCompliance/Bundles

operationId: `ListBundle`

Retrieve a list of all Bundles for an account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Status` | query | `bundle_enum_status` |  | The verification status of the Bundle resource. Please refer to [Bundle Statuses](https://www.twilio.com/docs/phone-numbers/regulatory/api/bundles#bundle-statuses) for more details. |
| `BundleSids` | query | string |  | A comma-separated list of Bundle SIDs to filter the results (maximum 20). Each Bundle SID must match `^BU[0-9a-fA-F]{32}$`. |
| `FriendlyName` | query | string |  | The string that you assigned to describe the resource. The column can contain 255 variable characters. |
| `RegulationSid` | query | string |  | The unique string of a [Regulation resource](https://www.twilio.com/docs/phone-numbers/regulatory/api/regulations) that is associated to the Bundle resource. |
| `IsoCountry` | query | string |  | The 2-digit [ISO country code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) of the Bundle's phone number country ownership request. |
| `NumberType` | query | string |  | The type of phone number of the Bundle's ownership request. Can be `local`, `mobile`, `national`, or `toll-free`. |
| `EndUserType` | query | string enum: business, individual |  | The end user type of the regulation of the Bundle. Can be `business` or `individual`. |
| `HasValidUntilDate` | query | boolean |  | Indicates that the Bundle is a valid Bundle until a specified expiration date. |
| `SortBy` | query | `bundle_enum_sort_by` |  | Can be `valid-until` or `date-updated`. Defaults to `date-created`. |
| `SortDirection` | query | `bundle_enum_sort_direction` |  | Default is `DESC`. Can be `ASC` or `DESC`. |
| `ValidUntilDate` | query | string (date-time) |  | Date to filter Bundles having their `valid_until_date` before or after the specified date. Can be `ValidUntilDate>=` or `ValidUntilDate<=`. Both can be used in conjunction as well. [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) is the acceptable date format. |
| `ValidUntilDate<` | query | string (date-time) |  | Date to filter Bundles having their `valid_until_date` before or after the specified date. Can be `ValidUntilDate>=` or `ValidUntilDate<=`. Both can be used in conjunction as well. [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) is the acceptable date format. |
| `ValidUntilDate>` | query | string (date-time) |  | Date to filter Bundles having their `valid_until_date` before or after the specified date. Can be `ValidUntilDate>=` or `ValidUntilDate<=`. Both can be used in conjunction as well. [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) is the acceptable date format. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v2/RegulatoryCompliance/Bundles

operationId: `CreateBundle`

Create a new Bundle.

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes | The string that you assigned to describe the resource. |
| `Email` | string | yes | The email address that will receive updates when the Bundle resource changes status. |
| `StatusCallback` | string (uri) |  | The URL we call to inform your application of status changes. |
| `RegulationSid` | string |  | The unique string of a regulation that is associated to the Bundle resource. |
| `IsoCountry` | string |  | The [ISO country code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) of the Bundle's phone number country ownership request. |
| `EndUserType` | `bundle_enum_end_user_type` |  |  |
| `NumberType` | string |  | The type of phone number of the Bundle's ownership request. Can be `local`, `mobile`, `national`, or `toll-free`. |
| `IsTest` | boolean |  | Indicates that Bundle is a Test Bundle and will be Auto-Rejected |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `numbers.v2.regulatory_compliance.bundle` |

## GET /v2/RegulatoryCompliance/Bundles/{Sid}

operationId: `FetchBundle`

Fetch a specific Bundle instance.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The unique string that we created to identify the Bundle resource. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `numbers.v2.regulatory_compliance.bundle` |

## POST /v2/RegulatoryCompliance/Bundles/{Sid}

operationId: `UpdateBundle`

Updates a Bundle in an account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The unique string that we created to identify the Bundle resource. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Status` | `bundle_enum_status` |  |  |
| `StatusCallback` | string (uri) |  | The URL we call to inform your application of status changes. |
| `FriendlyName` | string |  | The string that you assigned to describe the resource. |
| `Email` | string |  | The email address that will receive updates when the Bundle resource changes status. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `numbers.v2.regulatory_compliance.bundle` |

## DELETE /v2/RegulatoryCompliance/Bundles/{Sid}

operationId: `DeleteBundle`

Delete a specific Bundle.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The unique string that we created to identify the Bundle resource. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
