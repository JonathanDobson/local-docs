# Twilio - Preview 1.0.0 — PreviewMarketplaceInstalledAddOnExtension

## GET /marketplace/InstalledAddOns/{InstalledAddOnSid}/Extensions/{Sid}

operationId: `FetchMarketplaceInstalledAddOnExtension`

Fetch an instance of an Extension for the Installed Add-on.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `InstalledAddOnSid` | path | string | yes | The SID of the InstalledAddOn resource with the extension to fetch. |
| `Sid` | path | string | yes | The SID of the InstalledAddOn Extension resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `preview.marketplace.installed_add_on.installed_add_on_extension` |

## POST /marketplace/InstalledAddOns/{InstalledAddOnSid}/Extensions/{Sid}

operationId: `UpdateMarketplaceInstalledAddOnExtension`

Update an Extension for an Add-on installation.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `InstalledAddOnSid` | path | string | yes | The SID of the InstalledAddOn resource with the extension to update. |
| `Sid` | path | string | yes | The SID of the InstalledAddOn Extension resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Enabled` | boolean | yes | Whether the Extension should be invoked. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `preview.marketplace.installed_add_on.installed_add_on_extension` |

## GET /marketplace/InstalledAddOns/{InstalledAddOnSid}/Extensions

operationId: `ListMarketplaceInstalledAddOnExtension`

Retrieve a list of Extensions for the Installed Add-on.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `InstalledAddOnSid` | path | string | yes | The SID of the InstalledAddOn resource with the extensions to read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
