# Twilio - Marketplace 1.0.0 — schemas

## marketplace.v1.TwilioServiceErrorResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `code` | integer (int32) |  |  |
| `message` | string |  |  |
| `params` | object |  |  |
| `more_info` | string |  | Link to Error Code References |
| `status` | integer (int32) |  | HTTP response status code |

## marketplace.v1.available_add_on

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the AvailableAddOn resource. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `description` | string |  | A short description of the Add-on's functionality. |
| `pricing_type` | string |  | How customers are charged for using this Add-on. |
| `configuration_schema` | object |  | The JSON object with the configuration that must be provided when installing a given Add-on. |
| `url` | string (uri) |  | The absolute URL of the resource. |
| `links` | object (uri-map) |  | The URLs of related resources. |

## marketplace.v1.available_add_on.available_add_on_extension

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the AvailableAddOnExtension resource. |
| `available_add_on_sid` | string |  | The SID of the AvailableAddOn resource to which this extension applies. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `product_name` | string |  | The name of the Product this Extension is used within. |
| `unique_name` | string |  | An application-defined string that uniquely identifies the resource. |
| `url` | string (uri) |  | The absolute URL of the resource. |

## marketplace.v1.installed_add_on

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the InstalledAddOn resource. This Sid can also be found in the Console on that specific Add-ons page as the 'Available Add-on Sid'. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the InstalledAddOn resource. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `description` | string |  | A short description of the Add-on's functionality. |
| `configuration` | object |  | The JSON object that represents the current configuration of installed Add-on. |
| `unique_name` | string |  | An application-defined string that uniquely identifies the resource. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the resource. |
| `links` | object (uri-map) |  | The URLs of related resources. |

## marketplace.v1.installed_add_on.billing_usage_response

| Field | Type | Required | Description |
|---|---|---|---|
| `billable_items` | array of object |  |  |
| `total_submitted` | number |  | Represents the total quantity submitted. |

## marketplace.v1.installed_add_on.installed_add_on_extension

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the InstalledAddOn Extension resource. |
| `installed_add_on_sid` | string |  | The SID of the InstalledAddOn resource to which this extension applies. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `product_name` | string |  | The name of the Product this Extension is used within. |
| `unique_name` | string |  | An application-defined string that uniquely identifies the resource. |
| `enabled` | boolean |  | Whether the Extension will be invoked. |
| `url` | string (uri) |  | The absolute URL of the resource. |

## marketplace.v1.installed_add_on.installed_add_on_usage

| Field | Type | Required | Description |
|---|---|---|---|
| `total_submitted` | number |  | Total amount in local currency that was billed in this request. Aggregates all billable_items that were successfully submitted. |
| `billable_items` | array of object | yes |  |

## marketplace.v1.module_data_management

| Field | Type | Required | Description |
|---|---|---|---|
| `url` | string (uri) |  | URL to query the subresource. |
| `sid` | string |  | ModuleSid that identifies this Listing. |
| `description` | object |  | A JSON object describing the module and is displayed under the Description tab of the Module detail page. You can define the main body of the description, highlight key features or aspects of the module and if applicable, provide code samples for developers |
| `support` | object |  | A JSON object containing information on how customers can obtain support for the module. Use this parameter to provide details such as contact information and support description. |
| `policies` | object |  | A JSON object describing the module's privacy and legal policies and is displayed under the Policies tab of the Module detail page. The maximum file size for Policies is 5MB |
| `module_info` | object |  | A JSON object containing essential attributes that define a module. This information is presented on the Module detail page in the Twilio Marketplace Catalog. You can pass the following attributes in the JSON object |
| `documentation` | object |  | A JSON object for providing comprehensive information, instructions, and resources related to the module |
| `configuration` | object |  | A JSON object for providing listing specific configuration. Contains button setup, notification url, among others. |
| `pricing` | object |  | A JSON object for providing Listing specific pricing information. |

## marketplace.v1.referral_conversion

| Field | Type | Required | Description |
|---|---|---|---|
| `converted_account_sid` | string |  |  |

## marketplace.v1.referral_records

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique identifier for this resource. |
| `account_sid` | string |  | The account sid that owns this record. |
| `net_revenue` | number |  | Net revenue collected as part of this record. |
| `filename` | string |  | Name of the file attached to the record. |
| `documentation_link` | string |  | Link to download record's invoice. |
| `date_created` | string (date-time) |  | The date and time in UTC when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in UTC when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the resource. |

