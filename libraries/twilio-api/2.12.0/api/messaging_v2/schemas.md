# Twilio - Messaging 1.0.0 — schemas

## channels_sender_enum_status

The status of the sender.

Type: string enum: CREATING, ONLINE, OFFLINE, PENDING_VERIFICATION, VERIFYING, ONLINE:UPDATING, TWILIO_REVIEW, DRAFT, STUBBED

## messaging.v2.channels_account_metadata.request

| Field | Type | Required | Description |
|---|---|---|---|
| `account_type` | string enum: ISV, DIRECT |  | Whether this account is an ISV (independent software vendor) or a direct customer. Only settable by a parent account. |
| `has_accepted_tos` | boolean |  | Whether this account has accepted the WhatsApp terms of service. Only settable by a parent account. |

## messaging.v2.channels_account_metadata.response

| Field | Type | Required | Description |
|---|---|---|---|
| `is_parent_account` | boolean |  | True if this account has no parent account. |
| `parent_account` | string |  | The account SID whose terms-of-service acceptance and account type this reflects: this account's own SID if is_parent_account is true, otherwise the parent's SID. |
| `has_accepted_tos` | boolean |  | Whether parent_account has accepted the WhatsApp terms of service. |
| `account_type` | string enum: ISV, DIRECT, NOT_SET_YET |  | parent_account's declared account type, or NOT_SET_YET if never set. |
| `business_portfolio_id` | string |  | The Meta business portfolio ID (formerly Meta Business Manager ID) of this account's own WhatsApp Business Account (a subaccount's own, not its parent's): the business the WABA is operated on behalf of, falling back to the business that owns it. Returned on fetch only, and omitted when the account has no WABA yet or the lookup failed. |

## messaging.v2.channels_sender.configuration

The configuration settings for creating a sender.

| Field | Type | Required | Description |
|---|---|---|---|
| `waba_id` | string |  | The ID of the WhatsApp Business Account (WABA) to use for this sender. |
| `verification_method` | string enum: sms, voice |  | The verification method. |
| `verification_code` | string |  | The verification code. |
| `voice_application_sid` | string |  | The SID of the Twilio Voice application. |
| `account_type` | string enum: ISV, ISVSubAccount |  | The account type for ISV Account Type Migration. Set to 'ISV' or 'ISVSubAccount' to configure, empty string to clear, or omit to preserve the existing value. |

## messaging.v2.channels_sender.fields.sender_id

The ID of the sender in `whatsapp:<E.164_PHONE_NUMBER>` format.

Type: string

## messaging.v2.channels_sender.offline_reasons

The reasons why the sender is offline.

Type: array of `messaging.v2.channels_sender.offline_reasons.items`

## messaging.v2.channels_sender.offline_reasons.items

| Field | Type | Required | Description |
|---|---|---|---|
| `code` | string |  | The error code. |
| `message` | string |  | The error message. |
| `more_info` | string (uri) |  | The URL to get more information about the error. |

## messaging.v2.channels_sender.profile

The profile information for the sender.

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string |  | The name of the sender. Required for WhatsApp senders and must follow [Meta's display name guidelines](https://www.facebook.com/business/help/757569725593362). On update, a WhatsApp sender's name is not changed synchronously: it is submitted to Meta for review, and `profile.name` continues to report the current active name until Meta approves the new one and the sender is automatically re-registered. Track progress with `pending_display_name_status` on Fetch Sender, and see `display_name_status` on the update response for the immediate outcome. Re-submitting the same name is how you retry applying a name Meta has already approved, for example after correcting the sender's two-step verification PIN. Meta permits a limited number of display name changes per 30-day period. |
| `about` | string |  | The profile about text for the sender. |
| `address` | string |  | The address of the sender. |
| `description` | string |  | The description of the sender. |
| `logo_url` | string |  | The logo URL of the sender. |
| `banner_url` | string |  | The banner URL of the sender. |
| `privacy_url` | string |  | The privacy URL of the sender. Must be a publicly accessible HTTP or HTTPS URI associated with the sender. |
| `terms_of_service_url` | string |  | The terms of service URL of the sender. |
| `accent_color` | string |  | The color theme of the sender. Must be in hex format and have at least a 4:5:1 contrast ratio against white. |
| `use_case` | string enum: PROMOTIONAL, TRANSACTIONAL, OTP, MULTI_USE |  | The messaging use case type for the RCS sender. Allowed values are `PROMOTIONAL`, `TRANSACTIONAL`, `OTP`, `MULTI_USE`. Defaults to `MULTI_USE` if not provided. Cannot be modified after launch. |
| `vertical` | string |  | The vertical of the sender. Allowed values are: - `Alcohol` - `Automotive` - `Beauty, Spa and Salon` - `Clothing and Apparel` - `Education` - `Entertainment` - `Event Planning and Service` - `Finance and Banking` - `Food and Grocery` - `Hotel and Lodging` - `Matrimony Service` - `Medical and Health` - `Non-profit` - `Online Gambling` - `OTC Drugs` - `Other` - `Physical Gambling` - `Professional Services` - `Public Service` - `Restaurant` - `Shopping and Retail` - `Travel and Transportation` |
| `websites` | object |  | The websites of the sender. |
| `emails` | object |  | The emails of the sender. |
| `phone_numbers` | object |  | The phone numbers of the sender. |

## messaging.v2.channels_sender.profile_generic_response

The profile information for the sender.

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string |  | The name of the sender. |
| `about` | string |  | The profile about text for the sender. |
| `address` | string |  | The address of the sender. |
| `description` | string |  | The description of the sender. |
| `logo_url` | string |  | The logo URL of the sender. |
| `banner_url` | string |  | The banner URL of the sender. |
| `privacy_url` | string |  | The privacy URL of the sender. Must be a publicly accessible HTTP or HTTPS URI associated with the sender. |
| `terms_of_service_url` | string |  | The terms of service URL of the sender. |
| `accent_color` | string |  | The color theme of the sender. Must be in hex format and have at least a 4:5:1 contrast ratio against white. |
| `use_case` | string enum: PROMOTIONAL, TRANSACTIONAL, OTP, MULTI_USE |  | The messaging use case type for the RCS sender. Allowed values are `PROMOTIONAL`, `TRANSACTIONAL`, `OTP`, `MULTI_USE`. Defaults to `MULTI_USE` if not provided. Cannot be modified after launch. |
| `vertical` | string |  | The vertical of the sender. Allowed values are: - `Alcohol` - `Automotive` - `Beauty, Spa and Salon` - `Clothing and Apparel` - `Education` - `Entertainment` - `Event Planning and Service` - `Finance and Banking` - `Food and Grocery` - `Hotel and Lodging` - `Matrimony Service` - `Medical and Health` - `Non-profit` - `Online Gambling` - `OTC Drugs` - `Other` - `Physical Gambling` - `Professional Services` - `Public Service` - `Restaurant` - `Shopping and Retail` - `Travel and Transportation` |
| `websites` | array of object |  | The websites of the sender. |
| `emails` | array of object |  | The emails of the sender. |
| `phone_numbers` | array of object |  | The phone numbers of the sender. |

## messaging.v2.channels_sender.properties

The additional properties for the sender.

| Field | Type | Required | Description |
|---|---|---|---|
| `quality_rating` | string |  | The quality rating of the sender. |
| `messaging_limit` | string |  | The messaging limit of the sender. |

## messaging.v2.channels_sender.requests.create

| Field | Type | Required | Description |
|---|---|---|---|
| `sender_id` | `messaging.v2.channels_sender.fields.sender_id` | yes |  |
| `friendly_name` | string |  | Optional display label for the sender in the Twilio Console. |
| `configuration` | `messaging.v2.channels_sender.configuration` |  |  |
| `webhook` | `messaging.v2.channels_sender.webhook` |  |  |
| `profile` | `messaging.v2.channels_sender.profile` |  |  |

## messaging.v2.channels_sender.requests.update

| Field | Type | Required | Description |
|---|---|---|---|
| `friendly_name` | string |  | Optional display label for the sender in the Twilio Console. |
| `configuration` | `messaging.v2.channels_sender.configuration` |  |  |
| `webhook` | `messaging.v2.channels_sender.webhook` |  |  |
| `profile` | `messaging.v2.channels_sender.profile` |  |  |

## messaging.v2.channels_sender.webhook

The configuration settings for webhooks.

| Field | Type | Required | Description |
|---|---|---|---|
| `callback_url` | string |  | The URL to send the webhook to. |
| `callback_method` | string enum: POST, PUT |  | The HTTP method for the webhook. |
| `fallback_url` | string |  | The URL to send the fallback webhook to. |
| `fallback_method` | string enum: POST, PUT |  | The HTTP method for the fallback webhook. |
| `status_callback_url` | string |  | The URL to send the status callback to. |
| `status_callback_method` | string |  | The HTTP method for the status callback. |

## messaging.v2.channels_sender_response

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The SID of the sender. |
| `status` | `channels_sender_enum_status` |  |  |
| `sender_id` | `messaging.v2.channels_sender.fields.sender_id` |  |  |
| `friendly_name` | string |  | Optional display label for the sender in the Twilio Console. |
| `configuration` | `messaging.v2.channels_sender.configuration` |  |  |
| `webhook` | `messaging.v2.channels_sender.webhook` |  |  |
| `profile` | `messaging.v2.channels_sender.profile_generic_response` |  |  |
| `pending_display_name` | string |  | WhatsApp only. The display name the most recent change applies to — awaiting Meta review, approved by Meta and awaiting re-registration, or, once `pending_display_name_status` is `COMPLETED`, the name now in effect (identical to `name`). Absent when no display name change has been made, and once a completed change stops being reported. |
| `pending_display_name_status` | string enum: PENDING_REVIEW, APPROVED, DECLINED, PIN_MISMATCH, REGISTRATION_FAILED, EXPIRED, COMPLETED |  | WhatsApp only. The status of the most recent display name change. `PENDING_REVIEW`, `APPROVED` and `DECLINED` are reported by Meta. `PIN_MISMATCH` and `REGISTRATION_FAILED` mean Meta approved the name but it could not be applied; `EXPIRED` means Meta's 14-day window to apply an approved name elapsed. In all three cases, re-submit the same `profile.name` to retry. `COMPLETED` means the name was approved and applied — `name` now returns it. A `COMPLETED` change is reported for 14 days after it completes and is absent afterwards, so treat its presence as "recently completed" rather than a permanent flag; use `pending_display_name_status_date` to tell how recent. Absent when no display name change has been made. |
| `pending_display_name_status_date` | string (date-time) |  | WhatsApp only. The date and time in UTC when `pending_display_name_status` last changed, specified in ISO 8601 format. Absent whenever `pending_display_name_status` is absent, so the three `pending_display_name*` fields are always present or absent together. |
| `properties` | `messaging.v2.channels_sender.properties` |  |  |
| `offline_reasons` | `messaging.v2.channels_sender.offline_reasons` |  |  |
| `compliance` | `messaging.v2.rcs_compliance_response` |  |  |
| `url` | string (uri) |  | The URL of the resource. |

## messaging.v2.channels_sender_update_response

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The SID of the sender. |
| `status` | `channels_sender_enum_status` |  |  |
| `sender_id` | `messaging.v2.channels_sender.fields.sender_id` |  |  |
| `friendly_name` | string |  | Optional display label for the sender in the Twilio Console. |
| `configuration` | `messaging.v2.channels_sender.configuration` |  |  |
| `webhook` | `messaging.v2.channels_sender.webhook` |  |  |
| `profile` | `messaging.v2.channels_sender.profile_generic_response` |  |  |
| `display_name_status` | string enum: updating, no_change, pending_review, error |  | WhatsApp only. The outcome of the display name operation in this request. Present only when the request included `profile.name`. `updating` — accepted; either submitted to Meta for review, or, when Meta had already approved this exact name, routed straight to re-registration. `no_change` — the name already matches the sender's active display name; nothing was submitted to Meta. `pending_review` — the same name is already under review at Meta; the existing request continues unchanged. `error` — the display name could not be processed, while other profile fields in the same request were still applied. Returned with a 202 and carries no error code or message. This covers every failure mode, including the case where Meta accepted the name but tracking could not be started — poll `pending_display_name_status` to establish the real state rather than assuming the name was rejected. When `profile.name` is the only field in the request, the failure is returned as an error response with a specific code instead of this status. |
| `properties` | `messaging.v2.channels_sender.properties` |  |  |
| `offline_reasons` | `messaging.v2.channels_sender.offline_reasons` |  |  |
| `compliance` | `messaging.v2.rcs_compliance_response` |  |  |
| `url` | string (uri) |  | The URL of the resource. |

## messaging.v2.domain_cert_v4

| Field | Type | Required | Description |
|---|---|---|---|
| `domain_sid` | string |  | The unique string that we created to identify the Domain resource. |
| `date_updated` | string (date-time) |  | Date that this Domain was last updated. |
| `date_expires` | string (date-time) |  | Date that the private certificate associated with this domain expires. You will need to update the certificate before that date to ensure your shortened links will continue to work. |
| `date_created` | string (date-time) |  | Date that this Domain was registered to the Twilio platform to create a new Domain object. |
| `domain_name` | string (uri) |  | Full url path for this domain. |
| `certificate_sid` | string |  | The unique string that we created to identify this Certificate resource. |
| `managed` | boolean |  | Boolean field that indicates whether the certificate is managed by Twilio or uploaded by the customer. |
| `requesting` | boolean |  | Boolean field that indicates whether a Twilio managed cert request is in progress or completed. True indicates a request is in progress and false indicates the request has completed or not requested yet. |
| `url` | string (uri) |  |  |
| `cert_in_validation` | object |  | Optional JSON field describing the status and upload date of a new certificate in the process of validation |

## messaging.v2.presigned_url.request

| Field | Type | Required | Description |
|---|---|---|---|
| `channel` | string enum: rcs, whatsapp |  | The sender channel the image is for. Defaults to rcs. A whatsapp image must be a logo, image/jpeg or image/png, and at most 5 MB, and is stored under the account's own prefix. |
| `imageContentMd5` | string | yes | Base64-encoded MD5 hash of the image |
| `imageContentType` | string | yes | MIME type of the image (e.g., image/png, image/jpeg) |
| `imageKind` | string | yes | Type of image (logo, hero, etc.) |
| `imageName` | string | yes | Name of the image file |
| `imageSizeBytes` | integer | yes | Size of the image in bytes |
| `imageHeight` | integer |  | Height of the image in pixels |
| `imageWidth` | integer |  | Width of the image in pixels |

## messaging.v2.presigned_url.response

| Field | Type | Required | Description |
|---|---|---|---|
| `expiresAt` | string (date-time) |  |  |
| `fetchUrl` | string |  |  |
| `uploadUrl` | string |  |  |
| `uploadFields` | object |  |  |

## messaging.v2.rcs_carrier

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string |  | The name of the carrier. For example, `Verizon` or `AT&T` for US. |
| `status` | `messaging.v2.rcs_carrier_status` |  |  |

## messaging.v2.rcs_carrier_status

The carrier-level status.

Type: string enum: UNKNOWN, UNLAUNCHED, CARRIER_REVIEW, APPROVED, REJECTED, SUSPENDED

## messaging.v2.rcs_compliance_country_response

| Field | Type | Required | Description |
|---|---|---|---|
| `country` | string | yes | The ISO 3166-1 alpha-2 country code. |
| `registration_sid` | string |  | The default compliance registration SID (e.g., from CR-Google) that applies to all countries unless overridden in the `countries` array. |
| `status` | `messaging.v2.rcs_country_status` |  |  |
| `carriers` | array of `messaging.v2.rcs_carrier` |  |  |

## messaging.v2.rcs_compliance_country_update_patch_response

| Field | Type | Required | Description |
|---|---|---|---|
| `country` | string | yes | The ISO 3166-1 alpha-2 country code. |
| `registration_sid` | string |  | The default compliance registration SID (e.g., from CR-Google) that applies to all countries unless overridden in the `countries` array. |
| `status` | `messaging.v2.rcs_country_status` |  |  |

## messaging.v2.rcs_compliance_patch_update_response

The KYC compliance information. This section consists of response to the request launch.

| Field | Type | Required | Description |
|---|---|---|---|
| `registration_sid` | string | yes | The default compliance registration SID (e.g., from CR-Google) that applies to all countries unless overridden within the `countries` array. |
| `countries` | array of `messaging.v2.rcs_compliance_country_update_patch_response` |  | A list of country-specific compliance details. |

## messaging.v2.rcs_compliance_response

The KYC compliance information. This section consists of response to the request launch.

| Field | Type | Required | Description |
|---|---|---|---|
| `registration_sid` | string | yes | The default compliance registration SID (e.g., from CR-Google) that applies to all countries unless overridden in the `countries` array. |
| `countries` | array of `messaging.v2.rcs_compliance_country_response` |  | A list of country-specific compliance details. |

## messaging.v2.rcs_country_status

The country-level status. Based on the aggregation of the carrier-level status.

Type: string enum: ONLINE, OFFLINE, TWILIO_REVIEW, PENDING_VERIFICATION

## messaging.v2.whatsapp.typing.indicator

- Payload for typing indicator request

| Field | Type | Required | Description |
|---|---|---|---|
| `channel` | string enum: whatsapp | yes | Shared channel identifier |
| `messageId` | string | yes | Message SID that identifies the conversation thread for the typing indicator. Must be a valid Twilio Message SID (SM*) or Media SID (MM*) from an existing WhatsApp conversation. |

