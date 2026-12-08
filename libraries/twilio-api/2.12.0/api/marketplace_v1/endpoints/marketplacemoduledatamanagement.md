# Twilio - Marketplace 1.0.0 — MarketplaceModuleDataManagement

## GET /v1/Listing/{Sid}

operationId: `FetchModuleDataManagement`

This endpoint returns the data of a given Listing. To find a Listing's SID, use the [Available Add-ons resource](/docs/marketplace/api/available-add-ons) or view its Listing details page in the Console by visiting the [Catalog](https://console.twilio.com/us1/develop/add-ons/catalog) or the [My Listings tab](https://console.twilio.com/us1/develop/add-ons/publish/my-listings) and selecting the Listing.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The unique identifier of a Listing. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `marketplace.v1.module_data_management` |

## POST /v1/Listing/{Sid}

operationId: `UpdateModuleDataManagement`

This endpoint updates the data of a given Listing. To find a Listing's SID, use the [Available Add-ons resource](https://www.twilio.com/docs/marketplace/api/available-add-ons) or view its Listing details page in the Console by visiting the [Catalog](https://console.twilio.com/us1/develop/add-ons/catalog) or the [My Listings tab](https://console.twilio.com/us1/develop/add-ons/publish/my-listings) and selecting the Listing. Only Listing owners are allowed to update the Listing.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | SID that uniquely identifies the Listing. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `ModuleInfo` | string |  | A JSON object containing essential attributes that define a Listing. |
| `Description` | string |  | A JSON object describing the Listing. You can define the main body of the description, highlight key features or aspects of the Listing, and provide code samples for developers if applicable. |
| `Documentation` | string |  | A JSON object for providing comprehensive information, instructions, and resources related to the Listing. |
| `Policies` | string |  | A JSON object describing the Listing's privacy and legal policies. The maximum file size for Policies is 5MB. |
| `Support` | string |  | A JSON object containing information on how Marketplace users can obtain support for the Listing. Use this parameter to provide details such as contact information and support description. |
| `Configuration` | string |  | A JSON object for providing Listing-specific configuration. Contains button setup, notification URL, and more. |
| `Pricing` | string |  | A JSON object for providing Listing's purchase options. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `marketplace.v1.module_data_management` |
| 304 | Not Modified |  |
