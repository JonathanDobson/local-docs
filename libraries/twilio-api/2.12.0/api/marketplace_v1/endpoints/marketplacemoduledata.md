# Twilio - Marketplace 1.0.0 — MarketplaceModuleData

## GET /v1/Listings

operationId: `FetchModuleDataForListingOwner`

This endpoint returns the Listings owned by the authenticated Account.

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Listings

operationId: `CreateModuleData`

This endpoint creates a Listing based on the given data.

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `ModuleInfo` | string |  | A JSON object containing essential attributes that define a Listing. |
| `Configuration` | string |  | A JSON object for providing Listing-specific configuration. Contains button setup, notification URL, and more. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `marketplace.v1.module_data_management` |
