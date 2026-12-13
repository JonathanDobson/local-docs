# Twilio - Messaging 1.0.0 — MessagingV1BrandRegistration

## GET /v1/a2p/BrandRegistrations/{Sid}

operationId: `FetchBrandRegistrations`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Brand Registration resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `messaging.v1.brand_registrations` |

## POST /v1/a2p/BrandRegistrations/{Sid}

operationId: `UpdateBrandRegistrations`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Brand Registration resource to update. |

| Response | Description | Body |
|---|---|---|
| 202 | Accepted | `messaging.v1.brand_registrations` |

## GET /v1/a2p/BrandRegistrations

operationId: `ListBrandRegistrations`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/a2p/BrandRegistrations

operationId: `CreateBrandRegistrations`

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `CustomerProfileBundleSid` | string | yes | Customer Profile Bundle Sid. |
| `A2PProfileBundleSid` | string | yes | A2P Messaging Profile Bundle Sid. |
| `BrandType` | string |  | Type of brand being created. One of: "STANDARD", "SOLE_PROPRIETOR". SOLE_PROPRIETOR is for low volume, SOLE_PROPRIETOR use cases. STANDARD is for all other use cases. |
| `Mock` | boolean |  | A boolean that specifies whether brand should be a mock or not. If true, brand will be registered as a mock brand. Defaults to false if no value is provided. |
| `SkipAutomaticSecVet` | boolean |  | A flag to disable automatic secondary vetting for brands which it would otherwise be done. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `messaging.v1.brand_registrations` |
