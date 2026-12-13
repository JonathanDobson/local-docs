# Twilio - Preview 1.0.0 — PreviewMarketplaceAvailableAddOn

## GET /marketplace/AvailableAddOns/{Sid}

operationId: `FetchMarketplaceAvailableAddOn`

Fetch an instance of an Add-on currently available to be installed.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the AvailableAddOn resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `preview.marketplace.available_add_on` |

## GET /marketplace/AvailableAddOns

operationId: `ListMarketplaceAvailableAddOn`

Retrieve a list of Add-ons currently available to be installed.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
