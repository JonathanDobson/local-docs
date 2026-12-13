# Twilio - Marketplace 1.0.0 — MarketplaceAvailableAddOnExtension

## GET /v1/AvailableAddOns/{AvailableAddOnSid}/Extensions

operationId: `ListAvailableAddOnExtension`

Retrieve a list of Extensions for the Available Add-on.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AvailableAddOnSid` | path | string | yes | The SID of the AvailableAddOn resource with the extensions to read. |
| `PageSize` | query | integer |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## GET /v1/AvailableAddOns/{AvailableAddOnSid}/Extensions/{Sid}

operationId: `FetchAvailableAddOnExtension`

Fetch an instance of an Extension for the Available Add-on.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AvailableAddOnSid` | path | string | yes | The SID of the AvailableAddOn resource with the extension to fetch. |
| `Sid` | path | string | yes | The SID of the AvailableAddOn Extension resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `marketplace.v1.available_add_on.available_add_on_extension` |
