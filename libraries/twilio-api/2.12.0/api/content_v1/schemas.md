# Twilio - Content 1.1.0 — schemas

## ContentApprovalRequest

Content approval request body

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string | yes | Name of the template. |
| `category` | string | yes | A WhatsApp recognized template category. |
| `send_ttl_seconds` | integer |  | Time-to-live in seconds for attempting to send a message with this Content |
| `bid_amount` | integer (int32) |  | Maximum price per 1,000 message deliveries, expressed in the WABA currency's smallest unit (cents for USD). Only valid for MARKETING templates onboarded to Max Pricing. |

## ContentApprovalUpdateRequest

Content approval update request body. Only bid_amount can be updated.

| Field | Type | Required | Description |
|---|---|---|---|
| `bid_amount` | integer (int32) | yes | Maximum price per 1,000 message deliveries, expressed in the WABA currency's smallest unit (cents for USD). Only valid for MARKETING templates onboarded to Max Pricing. |

## ContentCreateRequest

Content creation request body

| Field | Type | Required | Description |
|---|---|---|---|
| `friendly_name` | string |  | User defined name of the content |
| `variables` | object |  | Key value pairs of variable name to value |
| `language` | string | yes | Language code for the content |
| `types` | `types` | yes |  |

## ContentUpdateRequest

Content update request body

| Field | Type | Required | Description |
|---|---|---|---|
| `friendly_name` | string |  | User defined name of the content |
| `variables` | object |  | Key value pairs of variable name to value |
| `language` | string |  | Language code for the content |
| `types` | `types` | yes |  |

## authenticationAction

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | `authenticationActionType` | yes |  |
| `copy_code_text` | string | yes |  |

## authenticationActionType

Type: string enum: COPY_CODE

## authenticationActions

Type: array of `authenticationAction`

## callToActionAction

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | `callToActionActionType` | yes |  |
| `title` | string |  |  |
| `url` | string |  |  |
| `phone` | string |  |  |
| `code` | string |  |  |
| `id` | string |  |  |

## callToActionActionType

Type: string enum: URL, PHONE_NUMBER, COPY_CODE, VOICE_CALL, VOICE_CALL_REQUEST, REQUEST_CONTACT_INFO

## callToActionActions

Type: array of `callToActionAction`

## cardAction

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | `cardActionType` | yes |  |
| `title` | string |  |  |
| `url` | string |  |  |
| `phone` | string |  |  |
| `id` | string |  |  |
| `code` | string |  |  |
| `webview_size` | `webviewSizeType` |  |  |
| `digitable_line` | string |  |  |
| `latitude` | string |  |  |
| `longitude` | string |  |  |
| `label` | string |  |  |
| `startTime` | string |  | RFC 3339 timestamp, for CALENDAR_EVENT (RCS only). |
| `endTime` | string |  | RFC 3339 timestamp, for CALENDAR_EVENT (RCS only). |
| `eventTitle` | string |  |  |
| `eventDescription` | string |  |  |
| `fallbackURL` | string |  |  |

## cardActionType

Type: string enum: URL, PHONE_NUMBER, QUICK_REPLY, COPY_CODE, VOICE_CALL, PIX, BOLETO, PAYMENT_LINK, REQUEST_LOCATION, VIEW_LOCATION, CALENDAR_EVENT

## cardActions

Type: array of `cardAction`

## carouselAction

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | `carouselActionType` | yes |  |
| `title` | string | yes |  |
| `url` | string |  |  |
| `phone` | string |  |  |
| `id` | string |  |  |

## carouselActionType

Type: string enum: URL, PHONE_NUMBER, QUICK_REPLY

## carouselActions

Type: array of `carouselAction`

## carouselCard

| Field | Type | Required | Description |
|---|---|---|---|
| `title` | string |  |  |
| `body` | string | yes |  |
| `media` | string | yes |  |
| `actions` | `carouselActions` | yes |  |

## carouselCards

Type: array of `carouselCard`

## catalogItem

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string |  |  |
| `section_title` | string |  |  |
| `name` | string |  |  |
| `media_url` | string |  |  |
| `price` | number |  |  |
| `description` | string |  |  |

## catalogItems

Type: array of `catalogItem`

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
| `types` | object |  | The [Content types](https://www.twilio.com/docs/content-api/content-types-overview) (e.g. twilio/text) for this Content resource. |
| `url` | string (uri) |  | The URL of the resource, relative to `https://content.twilio.com`. |
| `links` | object (uri-map) |  | A list of links related to the Content resource, such as approval_fetch and approval_create |

## content.v1.content.approval_create

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string |  |  |
| `category` | string |  |  |
| `content_type` | string |  |  |
| `status` | string |  |  |
| `rejection_reason` | string |  |  |
| `allow_category_change` | boolean |  |  |
| `send_ttl_seconds` | integer (int32) |  | Time-to-live in seconds for attempting to send a message with this Content |
| `bid_amount` | integer (int32) |  | Maximum price per 1,000 message deliveries, expressed in the WABA currency's smallest unit (cents for USD). Only set for MARKETING templates onboarded to Max Pricing. |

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
| `types` | object |  | The [Content types](https://www.twilio.com/docs/content-api/content-types-overview) (e.g. twilio/text) for this Content resource. |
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
| `types` | object |  | The [Content types](https://www.twilio.com/docs/content-api/content-types-overview) (e.g. twilio/text) for this Content resource. |
| `legacy_template_name` | string |  | The string name of the legacy content template associated with this Content resource, unique across all template names for its account. Only lowercase letters, numbers and underscores are allowed |
| `legacy_body` | string |  | The string body field of the legacy content template associated with this Content resource |
| `url` | string (uri) |  | The URL of the resource, relative to `https://content.twilio.com`. |

## flowsPage

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes |  |
| `next_page_id` | string |  |  |
| `title` | string | yes |  |
| `subtitle` | string |  |  |
| `layout` | `flowsPageComponents` | yes |  |

## flowsPageComponent

| Field | Type | Required | Description |
|---|---|---|---|
| `label` | string |  |  |
| `type` | string | yes |  |

## flowsPageComponents

Type: array of `flowsPageComponent`

## flowsPages

Type: array of `flowsPage`

## listItem

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes |  |
| `item` | string | yes |  |
| `description` | string |  |  |

## listItems

Type: array of `listItem`

## quickReplyAction

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | `quickReplyActionType` |  |  |
| `title` | string | yes |  |
| `id` | string |  |  |

## quickReplyActionType

Type: string enum: QUICK_REPLY

## quickReplyActions

Type: array of `quickReplyAction`

## twilioCallToAction

twilio/call-to-action buttons let recipients tap to trigger actions such as launching a website or making a phone call.

| Field | Type | Required | Description |
|---|---|---|---|
| `body` | string | yes |  |
| `actions` | `callToActionActions` | yes |  |

## twilioCard

twilio/card is a structured template which can be used to send a series of related information. It must include a title and at least one additional field.

| Field | Type | Required | Description |
|---|---|---|---|
| `title` | string |  |  |
| `subtitle` | string |  |  |
| `media` | array of string |  |  |
| `actions` | `cardActions` |  |  |

## twilioCarousel

twilio/carousel templates allow you to send a single text message accompanied by a set of up to 10 carousel cards in a horizontally scrollable view

| Field | Type | Required | Description |
|---|---|---|---|
| `body` | string | yes |  |
| `cards` | `carouselCards` | yes |  |

## twilioCatalog

twilio/catalog type lets recipients view list of catalog products, ask questions about products, order products.

| Field | Type | Required | Description |
|---|---|---|---|
| `title` | string |  |  |
| `body` | string | yes |  |
| `subtitle` | string |  |  |
| `id` | string |  |  |
| `items` | `catalogItems` |  |  |
| `dynamic_items` | string |  |  |

## twilioFlows

twilio/flows templates allow you to send multiple messages in a set order with text or select options

| Field | Type | Required | Description |
|---|---|---|---|
| `body` | string | yes |  |
| `button_text` | string | yes |  |
| `subtitle` | string |  |  |
| `media_url` | string |  |  |
| `pages` | `flowsPages` | yes |  |
| `type` | string | yes |  |

## twilioListPicker

twilio/list-picker includes a menu of up to 10 options, which offers a simple way for users to make a selection.

| Field | Type | Required | Description |
|---|---|---|---|
| `body` | string | yes |  |
| `button` | string | yes |  |
| `items` | `listItems` | yes |  |

## twilioLocation

twilio/location type contains a location pin and an optional label, which can be used to enhance delivery notifications or connect recipients to physical experiences you offer.

| Field | Type | Required | Description |
|---|---|---|---|
| `latitude` | number | yes |  |
| `longitude` | number | yes |  |
| `label` | string |  |  |
| `id` | string |  |  |
| `address` | string |  |  |

## twilioMedia

twilio/media is used to send file attachments, or to send long text via MMS in the US and Canada. As such, the twilio/media type must contain at least ONE of text or media content.

| Field | Type | Required | Description |
|---|---|---|---|
| `body` | string |  |  |
| `media` | array of string | yes |  |

## twilioQuickReply

twilio/quick-reply templates let recipients tap, rather than type, to respond to the message.

| Field | Type | Required | Description |
|---|---|---|---|
| `body` | string | yes |  |
| `actions` | `quickReplyActions` | yes |  |

## twilioSchedule

twilio/schedule templates allow us to send a message with a schedule with different time slots

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes |  |
| `title` | string | yes |  |
| `time_slots` | string | yes |  |

## twilioText

Type containing only plain text-based content

| Field | Type | Required | Description |
|---|---|---|---|
| `body` | string | yes |  |

## types

Content types

| Field | Type | Required | Description |
|---|---|---|---|
| `twilio/text` | `twilioText` |  |  |
| `twilio/media` | `twilioMedia` |  |  |
| `twilio/location` | `twilioLocation` |  |  |
| `twilio/list-picker` | `twilioListPicker` |  |  |
| `twilio/call-to-action` | `twilioCallToAction` |  |  |
| `twilio/quick-reply` | `twilioQuickReply` |  |  |
| `twilio/card` | `twilioCard` |  |  |
| `twilio/catalog` | `twilioCatalog` |  |  |
| `twilio/carousel` | `twilioCarousel` |  |  |
| `twilio/flows` | `twilioFlows` |  |  |
| `twilio/schedule` | `twilioSchedule` |  |  |
| `whatsapp/card` | `whatsappCard` |  |  |
| `whatsapp/authentication` | `whatsappAuthentication` |  |  |
| `whatsapp/flows` | `whatsappFlows` |  |  |

## webviewSizeType

Type: string enum: TALL, FULL, HALF, NONE

## whatsappAuthentication

whatsApp/authentication templates let companies deliver WA approved one-time-password button.

| Field | Type | Required | Description |
|---|---|---|---|
| `add_security_recommendation` | boolean |  |  |
| `code_expiration_minutes` | number |  |  |
| `actions` | `authenticationActions` | yes |  |

## whatsappCard

whatsapp/card is a structured template which can be used to send a series of related information. It must include a body and at least one additional field.

| Field | Type | Required | Description |
|---|---|---|---|
| `body` | string | yes |  |
| `footer` | string |  |  |
| `media` | array of string |  |  |
| `header_text` | string |  |  |
| `actions` | `cardActions` |  |  |

## whatsappFlows

whatsapp/flows templates allow you to send multiple messages in a set order with text or select options

| Field | Type | Required | Description |
|---|---|---|---|
| `body` | string | yes |  |
| `button_text` | string | yes |  |
| `subtitle` | string |  |  |
| `media_url` | string |  |  |
| `flow_id` | string | yes |  |
| `flow_token` | string |  |  |
| `flow_first_page_id` | string |  |  |
| `is_flow_first_page_endpoint` | boolean |  |  |

