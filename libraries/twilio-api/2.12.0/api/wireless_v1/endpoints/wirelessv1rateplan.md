# Twilio - Wireless 1.0.0 — WirelessV1RatePlan

## GET /v1/RatePlans

operationId: `ListRatePlan`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/RatePlans

operationId: `CreateRatePlan`

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `UniqueName` | string |  | An application-defined string that uniquely identifies the resource. It can be used in place of the resource's `sid` in the URL to address the resource. |
| `FriendlyName` | string |  | A descriptive string that you create to describe the resource. It does not have to be unique. |
| `DataEnabled` | boolean |  | Whether SIMs can use GPRS/3G/4G/LTE data connectivity. |
| `DataLimit` | integer |  | The total data usage (download and upload combined) in Megabytes that the Network allows during one month on the home network (T-Mobile USA). The metering period begins the day of activation and ends on the same day in the following month. Can be up to 2TB and the default value is `1000`. |
| `DataMetering` | string |  | The model used to meter data usage. Can be: `payg` and `quota-1`, `quota-10`, and `quota-50`. Learn more about the available [data metering models](https://www.twilio.com/docs/iot/wireless/api/rateplan-resource#payg-vs-quota-data-plans). |
| `MessagingEnabled` | boolean |  | Whether SIMs can make, send, and receive SMS using [Commands](https://www.twilio.com/docs/iot/wireless/api/command-resource). |
| `VoiceEnabled` | boolean |  | Deprecated. |
| `NationalRoamingEnabled` | boolean |  | Whether SIMs can roam on networks other than the home network (T-Mobile USA) in the United States. See [national roaming](https://www.twilio.com/docs/iot/wireless/api/rateplan-resource#national-roaming). |
| `InternationalRoaming` | array of string |  | The list of services that SIMs capable of using GPRS/3G/4G/LTE data connectivity can use outside of the United States. Can contain: `data` and `messaging`. |
| `NationalRoamingDataLimit` | integer |  | The total data usage (download and upload combined) in Megabytes that the Network allows during one month on non-home networks in the United States. The metering period begins the day of activation and ends on the same day in the following month. Can be up to 2TB. See [national roaming](https://www.twilio.com/docs/iot/wireless/api/rateplan-resource#national-roaming) for more info. |
| `InternationalRoamingDataLimit` | integer |  | The total data usage (download and upload combined) in Megabytes that the Network allows during one month when roaming outside the United States. Can be up to 2TB. |
| `DataLimitStrategy` | `rate_plan_enum_data_limit_strategy` |  |  |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `wireless.v1.rate_plan` |

## GET /v1/RatePlans/{Sid}

operationId: `FetchRatePlan`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the RatePlan resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `wireless.v1.rate_plan` |

## POST /v1/RatePlans/{Sid}

operationId: `UpdateRatePlan`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the RatePlan resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `UniqueName` | string |  | An application-defined string that uniquely identifies the resource. It can be used in place of the resource's `sid` in the URL to address the resource. |
| `FriendlyName` | string |  | A descriptive string that you create to describe the resource. It does not have to be unique. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `wireless.v1.rate_plan` |

## DELETE /v1/RatePlans/{Sid}

operationId: `DeleteRatePlan`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the RatePlan resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
