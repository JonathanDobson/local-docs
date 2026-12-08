# Twilio - Preview 1.0.0 — PreviewMarketplaceInstalledAddOn

## GET /marketplace/InstalledAddOns

operationId: `ListMarketplaceInstalledAddOn`

Retrieve a list of Add-ons currently installed on this Account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /marketplace/InstalledAddOns

operationId: `CreateMarketplaceInstalledAddOn`

Install an Add-on for the Account specified.

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `AvailableAddOnSid` | string | yes | The SID of the AvaliableAddOn to install. |
| `AcceptTermsOfService` | boolean | yes | Whether the Terms of Service were accepted. |
| `Configuration` | object |  | The JSON object that represents the configuration of the new Add-on being installed. |
| `UniqueName` | string |  | An application-defined string that uniquely identifies the resource. This value must be unique within the Account. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `preview.marketplace.installed_add_on` |

## GET /marketplace/InstalledAddOns/{Sid}

operationId: `FetchMarketplaceInstalledAddOn`

Fetch an instance of an Add-on currently installed on this Account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the InstalledAddOn resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `preview.marketplace.installed_add_on` |

## POST /marketplace/InstalledAddOns/{Sid}

operationId: `UpdateMarketplaceInstalledAddOn`

Update an Add-on installation for the Account specified.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the InstalledAddOn resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Configuration` | object |  | Valid JSON object that conform to the configuration schema exposed by the associated AvailableAddOn resource. This is only required by Add-ons that need to be configured |
| `UniqueName` | string |  | An application-defined string that uniquely identifies the resource. This value must be unique within the Account. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `preview.marketplace.installed_add_on` |

## DELETE /marketplace/InstalledAddOns/{Sid}

operationId: `DeleteMarketplaceInstalledAddOn`

Remove an Add-on installation from your account

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the InstalledAddOn resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
