# Twilio - Content 1.0.0 — schemas

## content.v1.content

| Field | Type | Required | Description |
|---|---|---|---|
| `date_created` | string (date-time) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT that the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `sid` | string |  | The unique string that that we created to identify the Content resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/usage/api/account) that created Content resource. |
| `friendly_name` | string |  | A string name used to describe the Content resource. Not visible to the end recipient. |
| `language` | string |  | Two-letter (ISO 639-1) language code (e.g., en) identifying the language the Content resource is in. |
| `variables` | object |  | Defines the default placeholder values for variables included in the Content resource. e.g. {"1": "Customer_Name"}. |
| `types` | object |  | The [Content types](https://www.twilio.com/docs/content/content-types-overview) (e.g. twilio/text) for this Content resource. |
| `url` | string (uri) |  | The URL of the resource, relative to `https://content.twilio.com`. |
| `links` | object (uri-map) |  | A list of links related to the Content resource, such as approval_fetch and approval_create |

## content.v1.content.approval_fetch

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that that we created to identify the Content resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/usage/api/account) that created Content resource. |
| `whatsapp` | object |  | Contains the whatsapp approval information for the Content resource, with fields such as approval status, rejection reason, and category, amongst others. |
| `url` | string (uri) |  | The URL of the resource, relative to `https://content.twilio.com`. |

## content.v1.content_and_approvals

| Field | Type | Required | Description |
|---|---|---|---|
| `date_created` | string (date-time) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT that the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `sid` | string |  | The unique string that that we created to identify the Content resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/usage/api/account) that created Content resource. |
| `friendly_name` | string |  | A string name used to describe the Content resource. Not visible to the end recipient. |
| `language` | string |  | Two-letter (ISO 639-1) language code (e.g., en) identifying the language the Content resource is in. |
| `variables` | object |  | Defines the default placeholder values for variables included in the Content resource. e.g. {"1": "Customer_Name"}. |
| `types` | object |  | The [Content types](https://www.twilio.com/docs/content/content-types-overview) (e.g. twilio/text) for this Content resource. |
| `approval_requests` | object |  | The submitted information and approval request status of the Content resource. |

## content.v1.legacy_content

| Field | Type | Required | Description |
|---|---|---|---|
| `date_created` | string (date-time) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT that the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `sid` | string |  | The unique string that that we created to identify the Content resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/usage/api/account) that created Content resource. |
| `friendly_name` | string |  | A string name used to describe the Content resource. Not visible to the end recipient. |
| `language` | string |  | Two-letter (ISO 639-1) language code (e.g., en) identifying the language the Content resource is in. |
| `variables` | object |  | Defines the default placeholder values for variables included in the Content resource. e.g. {"1": "Customer_Name"}. |
| `types` | object |  | The [Content types](https://www.twilio.com/docs/content/content-types-overview) (e.g. twilio/text) for this Content resource. |
| `legacy_template_name` | string |  | The string name of the legacy content template associated with this Content resource, unique across all template names for its account. Only lowercase letters, numbers and underscores are allowed |
| `legacy_body` | string |  | The string body field of the legacy content template associated with this Content resource |
| `url` | string (uri) |  | The URL of the resource, relative to `https://content.twilio.com`. |

