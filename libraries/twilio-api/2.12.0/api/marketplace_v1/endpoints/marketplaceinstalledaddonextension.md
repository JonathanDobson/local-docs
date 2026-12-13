# Twilio - Marketplace 1.0.0 — MarketplaceInstalledAddOnExtension

## GET /v1/InstalledAddOns/{InstalledAddOnSid}/Extensions

operationId: `ListInstalledAddOnExtension`

Retrieve a list of Extensions for the Installed Add-on.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `InstalledAddOnSid` | path | string | yes | The SID of the InstalledAddOn resource with the extensions to read. |
| `PageSize` | query | integer |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## GET /v1/InstalledAddOns/{InstalledAddOnSid}/Extensions/{Sid}

operationId: `FetchInstalledAddOnExtension`

Fetch an instance of an Extension for the Installed Add-on.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `InstalledAddOnSid` | path | string | yes | The SID of the InstalledAddOn resource with the extension to fetch. |
| `Sid` | path | string | yes | The SID of the InstalledAddOn Extension resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `marketplace.v1.installed_add_on.installed_add_on_extension` |

## POST /v1/InstalledAddOns/{InstalledAddOnSid}/Extensions/{Sid}

operationId: `UpdateInstalledAddOnExtension`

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
| 200 | OK | `marketplace.v1.installed_add_on.installed_add_on_extension` |
