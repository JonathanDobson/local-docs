# Twilio - Numbers 1.0.0 — schemas

## authorization_document_enum_status

The status of the authorization document. Can be: `opened`, `signing`, `signed`, `canceled`, or `failed`.

Type: string enum: opened, signing, signed, canceled, failed

## bulk_eligibility_enum_eligibility_status

Type: string enum: ineligible, eligible

## bulk_eligibility_enum_eligibility_sub_status

Type: string enum: country-ineligible, number-format-ineligible, number-type-ineligible, carrier-ineligible, already-in-twilio, internal-processing-error, invalid-phone-number, invalid-hosting-account-sid, eligible, eligible-by-manual-process

## dependent_order_enum_status

The status of the hosted number order. Can be: `twilio-processing`, `received`, `pending-verification`, `verified`, `pending-loa`, `carrier-processing`, `testing`, `completed`, `failed`, or `action-required`.

Type: string enum: twilio-processing, received, pending-verification, verified, pending-loa, carrier-processing, testing, completed, failed, action-required

## dependent_order_enum_verification_type

The method used to verify ownership of the number to be hosted. Can be: `phone-call` or `phone-bill` and the default is `phone-call`.

Type: string enum: phone-call, phone-bill

## eligibility_enum_eligibility_status

Type: string enum: ineligible, eligible

## eligibility_enum_eligibility_sub_status

Type: string enum: country-ineligible, number-format-ineligible, number-type-ineligible, carrier-ineligible, already-in-twilio, internal-processing-error, invalid-phone-number, invalid-hosting-account-sid, eligible

## hosted_number_order_enum_status

The status of the hosted number order. Can be: `twilio-processing`, `received`, `pending-verification`, `verified`, `pending-loa`, `carrier-processing`, `testing`, `completed`, `failed`, or `action-required`.

Type: string enum: twilio-processing, received, pending-verification, verified, pending-loa, carrier-processing, testing, completed, failed, action-required

## hosted_number_order_enum_verification_type

The method used to verify ownership of the number to be hosted. Can be: `phone-call` or `phone-bill` and the default is `phone-call`.

Type: string enum: phone-call, phone-bill

## numbers.v1.a2p_brand_campaign_compliance_registration_sids

| Field | Type | Required | Description |
|---|---|---|---|
| `campaignComplianceRegistrationSid` | string |  | Sid associated with campaign compliance registration |
| `brandComplianceRegistrationSid` | string |  | Sid associated with brand compliance registration |

## numbers.v1.a2p_registration_details

| Field | Type | Required | Description |
|---|---|---|---|
| `accountSid` | string | yes | Account Sid that the phone number belongs to in Twilio. This is only returned for phone numbers that already exist in Twilio’s inventory and belong to your account or sub account. |
| `phoneNumberSid` | string | yes | Phone Number SID for the requested phone number resource |
| `phoneNumber` | string | yes |  |
| `externalPhoneNumberStatus` | string | yes |  |
| `campaignSid` | string |  | Campaign Sid associated with the phone number |
| `messagingServiceSid` | string |  | Messaging Service Sid that the number is associated with |
| `externalCampaignId` | string |  | The identifier for a campaign in the registrar. Typically, this is the TCR Campaign Id. |
| `lastUpdated` | string (date-time) |  | The date and time when the A2P registration details were last updated |

## numbers.v1.a2p_registration_details_campaign_list

| Field | Type | Required | Description |
|---|---|---|---|
| `data` | array of `numbers.v1.a2p_registration_details` | yes | List of A2P registration details for numbers in the campaign |
| `nextToken` | string |  | Token for pagination to retrieve the next page of results |

## numbers.v1.a2p_registration_details_fetch

Single A2P registration details response including brand and campaign compliance registration SIDs

| Field | Type | Required | Description |
|---|---|---|---|
| `accountSid` | string | yes | Account Sid that the phone number belongs to in Twilio. This is only returned for phone numbers that already exist in Twilio’s inventory and belong to your account or sub account. |
| `phoneNumberSid` | string | yes | Phone Number SID for the requested phone number resource |
| `phoneNumber` | string | yes |  |
| `externalPhoneNumberStatus` | string | yes |  |
| `campaignSid` | string |  | Campaign Sid associated with the phone number |
| `messagingServiceSid` | string |  | Messaging Service Sid that the number is associated with |
| `externalCampaignId` | string |  | The identifier for a campaign in the registrar. Typically, this is the TCR Campaign Id. |
| `lastUpdated` | string (date-time) |  | The date and time when the A2P registration details were last updated |
| `campaignComplianceRegistrationSid` | string |  | Sid associated with campaign compliance registration |
| `brandComplianceRegistrationSid` | string |  | Sid associated with brand compliance registration |

## numbers.v1.a2p_registration_details_list

| Field | Type | Required | Description |
|---|---|---|---|
| `data` | array of `numbers.v1.a2p_registration_details` | yes |  |

## numbers.v1.available_phone_number

| Field | Type | Required | Description |
|---|---|---|---|
| `Did` | string (phone-number) |  | The phone number in E.164 format. |
| `InventoryDidSid` | string |  | The unique string that identifies the inventory DID resource. |
| `FriendlyName` | string |  | A human-readable phone number in national format. |
| `Type` | string |  | The type of phone number. Can be Local, Mobile, TollFree, etc. |
| `Npa` | string |  | The North American Numbering Plan (NANP) area code of the phone number. |
| `Nxx` | string |  | The three-digit exchange code of the phone number. |
| `Locked` | boolean |  | Whether the phone number is locked for purchase. |
| `LockedUntil` | integer |  | The Unix timestamp when the phone number lock expires. |
| `Capabilities` | object |  | The set of Boolean properties that describes the SMS, MMS, Voice, and Fax capabilities of the phone number. |
| `Geography` | object |  | The geographic information associated with the phone number. |
| `AddressRequirements` | string |  | The type of Address resource the phone number requires. |
| `Certifications` | object |  | The certifications required for the phone number. |
| `Billing` | object |  | The billing information for the phone number. |
| `DateCreated` | string (date-time) |  | The date and time in GMT when the resource was created specified in ISO 8601 format. |
| `DateUpdated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in ISO 8601 format. |
| `Beta` | boolean |  | Whether the phone number is in beta. |
| `VoiceEmergencyCapable` | boolean |  | Whether the phone number can handle emergency calls. |
| `Flags` | object |  | The flags that describe the phone number features. |

## numbers.v1.bulk_eligibility

| Field | Type | Required | Description |
|---|---|---|---|
| `request_id` | string |  | The SID of the bulk eligibility check that you want to know about. |
| `url` | string (uri) |  | This is the url of the request that you're trying to reach out to locate the resource. |
| `results` | array of |  | The result set that contains the eligibility check response for each requested number, each result has at least the following attributes: phone_number: The requested phone number ,hosting_account_sid: The account sid where the phone number will be hosted, country: Phone number’s country, eligibility_status: Indicates the eligibility status of the PN (Eligible/Ineligible), eligibility_sub_status: Indicates the sub status of the eligibility , ineligibility_reason: Reason for number's ineligibility (if applicable), next_step: Suggested next step in the hosting process based on the eligibility status. |
| `friendly_name` | string |  | This is the string that you assigned as a friendly name for describing the eligibility check request. |
| `status` | string |  | This is the status of the bulk eligibility check request. (Example: COMPLETE, IN_PROGRESS) |
| `date_created` | string (date-time) |  |  |
| `date_completed` | string (date-time) |  |  |

## numbers.v1.create_embedded_registration_request

| Field | Type | Required | Description |
|---|---|---|---|
| `regulationId` | string | yes | The regulation for this registration. |
| `regulationVersion` | integer | yes | The regulation version. |
| `friendlyName` | string | yes | Human-readable name for the registration. |
| `statusNotificationEmail` | string (email) |  | Email address for registration status notifications. |
| `statusCallbackUrl` | string (uri) |  | The URL of this resource. |
| `comments` | string |  | Additional comments about the registration. |
| `themeSetId` | string |  | Theme ID for the Compliance Embeddable UI. |
| `data` | object | yes | Registration data organized by section (alphanumericSender, business, useCase, authorizedRepresentative, officer, businessAddress). |

## numbers.v1.create_embedded_registration_response

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | Registration identifier (BU-prefixed). |
| `regulationId` | string | yes | The regulation ID for this registration. |
| `regulationVersion` | integer | yes | The regulation version. |
| `friendlyName` | string | yes | The friendly name provided in the request. |
| `status` | string | yes | Registration status. Always DRAFT on creation. |
| `statusNotificationEmail` | string (email) |  | Email address for status notifications. |
| `statusCallbackUrl` | string |  | Callback URL for status webhooks. |
| `comments` | string |  | Additional comments. |
| `embeddedSession` | `numbers.v1.embedded_session` | yes |  |
| `data` | object | yes | Registration data echoed from the request. |
| `dateCreated` | string (date-time) | yes | Timestamp of creation. |
| `dateUpdated` | string (date-time) | yes | Timestamp of last update. |

## numbers.v1.create_embedded_session_request

| Field | Type | Required | Description |
|---|---|---|---|
| `themeSetId` | string |  | Theme ID for the Compliance Embeddable UI. Overrides the theme set during registration creation. |

## numbers.v1.create_embedded_session_response

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | Registration identifier (BU-prefixed). |
| `sessionId` | string | yes | Session ID for the compliance embeddable. |
| `sessionToken` | string | yes | Ephemeral session token for the compliance embeddable. |

## numbers.v1.eligibility

| Field | Type | Required | Description |
|---|---|---|---|
| `results` | array of |  | The result set that contains the eligibility check response for the requested number, each result has at least the following attributes: phone_number: The requested phone number ,hosting_account_sid: The account sid where the phone number will be hosted, date_last_checked: Datetime (ISO 8601) when the PN was last checked for eligibility, country: Phone number’s country, eligibility_status: Indicates the eligibility status of the PN (Eligible/Ineligible), eligibility_sub_status: Indicates the sub status of the eligibility , ineligibility_reason: Reason for number's ineligibility (if applicable), next_step: Suggested next step in the hosting process based on the eligibility status. |

## numbers.v1.embedded_session

| Field | Type | Required | Description |
|---|---|---|---|
| `sessionId` | string | yes | Session ID for the compliance embeddable. |
| `sessionToken` | string | yes | Ephemeral session token for the compliance embeddable. |

## numbers.v1.port_in_request_list

| Field | Type | Required | Description |
|---|---|---|---|
| `port_in_request_sid` | string |  | The SID of the Port-in request |
| `port_in_request_status` | string |  | Status of the Port In Request |
| `status_last_updated_timestamp` | string |  | The last updated timestamp of the request |
| `phone_numbers_requested` | integer |  | Amount of phone numbers requested |
| `phone_numbers_ported` | integer |  | Amount of phone numbers ported |
| `suggested_action` | string |  | Suggested action on this ticket |

## numbers.v1.port_in_request_list_meta

| Field | Type | Required | Description |
|---|---|---|---|
| `previous_token` | string |  |  |
| `next_token` | string |  |  |

## numbers.v1.porting_address

| Field | Type | Required | Description |
|---|---|---|---|
| `street` | string | yes | The street address, ex: 101 Spear St |
| `street_2` | string |  | The building information, ex : 5th floor. |
| `city` | string | yes | The city name, ex: San Francisco. |
| `state` | string | yes | The state name, ex: CA or California. Note this should match the losing carrier’s information exactly. So if they spell out the entire state’s name instead of abbreviating it, please do so. |
| `zip` | string | yes | The zip code, ex: 94105. |
| `country` | string | yes | The country, ex: USA. |

## numbers.v1.porting_bulk_phone_number_update_detail

| Field | Type | Required | Description |
|---|---|---|---|
| `port_in_phone_number_sid` | string | yes |  |
| `current_status` | string | yes |  |
| `requested_status` | string | yes |  |
| `error_message` | string |  | Error message explaining why the update failed |

## numbers.v1.porting_bulk_update_status_request

| Field | Type | Required | Description |
|---|---|---|---|
| `new_status` | string enum: in_review, waiting_for_signature, port_submitted, port_rejected, port_pending, canceled, completed, canceling | yes | The new status to set for the port in request. |
| `port_in_phone_number_requests` | array of object | yes |  |

## numbers.v1.porting_bulk_update_status_response

| Field | Type | Required | Description |
|---|---|---|---|
| `successful_updates` | array of `numbers.v1.porting_bulk_phone_number_update_detail` | yes |  |
| `failed_updates` | array of `numbers.v1.porting_bulk_phone_number_update_detail` | yes |  |

## numbers.v1.porting_losing_carrier_information

| Field | Type | Required | Description |
|---|---|---|---|
| `customer_name` | string | yes | Customer name as it is registered with the losing carrier. This can be an individual or a business name depending on the customer type selected. |
| `account_number` | string |  | The account number of the customer for the losing carrier. Only require for mobile phone numbers. |
| `account_telephone_number` | string |  | The account phone number of the customer for the losing carrier. |
| `address_sid` | string |  | If you already have an Address SID that represents the address needed for the LOA, you can provide an Address SID instead of providing the address object in the request body. This will copy the address into the port in request. If changes are made to the Address SID after port in request creation, those changes will not be reflected in the port in request. |
| `address` | `numbers.v1.porting_address` |  | The customer’s billing address with the losing carrier. It must match the address they have registered with the losing carrier. |
| `authorized_representative` | string | yes | The first and last name of the person listed with the losing carrier who is authorized to make changes on the account. |
| `authorized_representative_email` | string (email) | yes | Email address of the person (owner of the number) who will sign the letter of authorization for the port in request. This email address should belong to the person named in as the authorized representative. |
| `customer_type` | string enum: Business, Individual |  | The type of customer account in the losing carrier. This should either be: 'Individual' or 'Business'. |
| `authorized_representative_katakana` | string |  |  |
| `sub_municipality` | string |  |  |
| `building` | string |  |  |
| `katakana_name` | string |  |  |

## numbers.v1.porting_port_in

| Field | Type | Required | Description |
|---|---|---|---|
| `port_in_request_sid` | string |  | The SID of the Port In request. This is a unique identifier of the port in request. |
| `url` | string (uri) |  | The URL of this Port In request |
| `account_sid` | string |  | Account Sid or subaccount where the phone number(s) will be Ported |
| `notification_emails` | array of string |  | Additional emails to send a copy of the signed LOA to. |
| `target_port_in_date` | string (date) |  | Target date to port the number. We cannot guarantee that this date will be honored by the other carriers, please work with Ops to get a confirmation of the firm order commitment (FOC) date. Expected format is ISO Local Date, example: ‘2011-12-03`. This date must be at least 7 days in the future for US ports and 10 days in the future for Japanese ports. If a start and end range is provided, the date will be converted to its UTC equivalent with the ranges as reference and stored in UTC. We can't guarantee the exact date and time, as this depends on the losing carrier. |
| `target_port_in_time_range_start` | string |  | The earliest time that the port should occur on the target port in date. Expected format is ISO Offset Time, example: ‘10:15:00-08:00'. We can't guarantee the exact date and time, as this depends on the losing carrier. The time will be stored and returned as UTC standard timezone. |
| `target_port_in_time_range_end` | string |  | The latest time that the port should occur on the target port in date. Expected format is ISO Offset Time, example: ‘10:15:00-08:00'. We can't guarantee the exact date and time, as this depends on the losing carrier. The time will be stored and returned as UTC standard timezone. |
| `port_in_request_status` | string |  | The status of the port in request. The possible values are: In progress, Completed, Expired, In review, Waiting for Signature, Action Required, and Canceled. |
| `order_cancellation_reason` | string |  | If the order is cancelled this field will provide further context on the cause of the cancellation. |
| `losing_carrier_information` | `numbers.v1.porting_losing_carrier_information` |  | Details regarding the customer’s information with the losing carrier. These values will be used to generate the letter of authorization and should match the losing carrier’s data as closely as possible to ensure the port is accepted. |
| `phone_numbers` | array of `numbers.v1.porting_port_in_phone_number_result` |  |  |
| `bundle_sid` | string |  | The bundle sid is an optional identifier to reference a group of regulatory documents for a port request. |
| `portability_advance_carrier` | string |  | A field only required for Japan port in requests. It is a unique identifier for the donor carrier service the line is being ported from. |
| `auto_cancel_approval_numbers` | string |  | Japan specific field, indicates the number of phone numbers to automatically approve for cancellation. |
| `documents` | array of string |  | List of document SIDs for all phone numbers included in the port in request. At least one document SID referring to a document of the type Utility Bill is required. |
| `date_created` | string (date-time) |  |  |
| `support_ticket_id` | integer |  | Unique ID of the request's support ticket |
| `signature_request_url` | string (uri) |  |  |

## numbers.v1.porting_port_in_create

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string | yes | Account Sid or subaccount where the phone number(s) will be Ported |
| `documents` | array of string | yes | List of document SIDs for all phone numbers included in the port in request. At least one document SID referring to a document of the type Utility Bill is required. |
| `phone_numbers` | array of object |  | List of phone numbers to be ported. Maximum of 1,000 phone numbers per request. |
| `losing_carrier_information` | `numbers.v1.porting_losing_carrier_information` | yes | Details regarding the customer's information with the losing carrier. These values will be used to generate the letter of authorization and should match the losing carrier's data as closely as possible to ensure the port is accepted. |
| `notification_emails` | array of string |  | Additional emails to send a copy of the signed LOA to. |
| `target_port_in_date` | string (date) |  | Target date to port the number. We cannot guarantee that this date will be honored by the other carriers, please work with Ops to get a confirmation of the firm order commitment (FOC) date. Expected format is ISO Local Date, example: ‘2011-12-03`. This date must be at least 7 days in the future for US ports and 10 days in the future for Japanese ports. We can't guarantee the exact date and time, as this depends on the losing carrier |
| `target_port_in_time_range_start` | string |  | The earliest time that the port should occur on the target port in date. Expected format is ISO Offset Time, example: ‘10:15:00-08:00'. We can't guarantee the exact date and time, as this depends on the losing carrier |
| `target_port_in_time_range_end` | string |  | The latest time that the port should occur on the target port in date. Expected format is ISO Offset Time, example: ‘10:15:00-08:00'. We can't guarantee the exact date and time, as this depends on the losing carrier |
| `bundle_sid` | string |  | The bundle sid is an optional identifier to reference a group of regulatory documents for a port request. |
| `portability_advance_carrier` | string |  | A field only required for Japan port in requests. It is a unique identifier for the donor carrier service the line is being ported from. |
| `auto_cancel_approval_numbers` | string |  | Japan specific field, indicates the number of phone numbers to automatically approve for cancellation. |

## numbers.v1.porting_port_in_phone_number

| Field | Type | Required | Description |
|---|---|---|---|
| `port_in_request_sid` | string |  | The unique identifier for the port in request that this phone number is associated with. |
| `phone_number_sid` | string |  | The unique identifier for this phone number associated with this port in request. |
| `url` | string (uri) |  | URL reference for this resource. |
| `account_sid` | string |  | Account Sid or subaccount where the phone number(s) will be Ported. |
| `phone_number_type` | string |  | The number type of the phone number. This can be: toll-free, local, mobile or unknown. This field may be null if the number is not portable or if the portability for a number has not yet been evaluated. |
| `date_created` | string (date-time) |  | The timestamp for when this port in phone number was created. |
| `country` | string (iso-country-code) |  | The ISO country code that this number is associated with. This field may be null if the number is not portable or if the portability for a number has not yet been evaluated. |
| `missing_required_fields` | boolean |  | Indicates if the phone number is missing required fields such as a PIN or account number. This field may be null if the number is not portable or if the portability for a number has not yet been evaluated. |
| `last_updated` | string (date-time) |  | Timestamp indicating when the Port In Phone Number resource was last modified. |
| `phone_number` | string (phone-number) |  | Phone number to be ported. This will be in the E164 Format. |
| `portable` | boolean |  | If the number is portable by Twilio or not. This field may be null if the number portability has not yet been evaluated. If a number is not portable reference the `not_portability_reason_code` and `not_portability_reason` fields for more details |
| `not_portability_reason` | string |  | The not portability reason code description. This field may be null if the number is portable or if the portability for a number has not yet been evaluated. |
| `not_portability_reason_code` | integer |  | The not portability reason code. This field may be null if the number is portable or if the portability for a number has not yet been evaluated. |
| `port_in_phone_number_status` | string |  | The status of the port in phone number. |
| `port_out_pin` | integer |  | The pin required by the losing carrier to do the port out. |
| `rejection_reason` | string |  | The description of the rejection reason provided by the losing carrier. This field may be null if the number has not been rejected by the losing carrier. |
| `rejection_reason_code` | integer |  | The code for the rejection reason provided by the losing carrier. This field may be null if the number has not been rejected by the losing carrier. |
| `port_date` | string (date-time) |  | The timestamp the phone number will be ported. This will only be set once a port date has been confirmed. Not all carriers can guarantee a specific time on the port date. Twilio will try its best to get the port completed by this time on the port date. Please subscribe to webhooks for confirmation on when a port has actually been completed. |

## numbers.v1.porting_port_in_phone_number_result

| Field | Type | Required | Description |
|---|---|---|---|
| `not_portability_reason` | string |  | The not portability reason code description. This field may be null if the number is portable or if the portability for a number has not yet been evaluated. |
| `not_portability_reason_code` | integer |  | The not portability reason code. This field may be null if the number is portable or if the portability for a number has not yet been evaluated. |
| `number_type` | string |  | The number type of the phone number. This can be: toll-free, local, mobile or unknown. This field may be null if the number is not portable or if the portability for a number has not yet been evaluated. |
| `phone_number` | string |  | Phone number to be ported. This will be in the E164 Format. |
| `port_date` | string (date-time) |  | The timestamp the phone number will be ported. This will only be set once a port date has been confirmed. Not all carriers can guarantee a specific time on the port date. Twilio will try its best to get the port completed by this time on the port date. Please subscribe to webhooks for confirmation on when a port has actually been completed. |
| `port_in_phone_number_sid` | string |  | The SID of the Phone number. This is a unique identifier of the phone number. |
| `port_in_phone_number_status` | string |  | The status of the port in phone number. |
| `portable` | boolean |  | Whether the number is portable by Twilio or not. This field may be null if the number portability has not yet been evaluated. If a number is not portable reference the `not_portability_reason_code` and `not_portability_reason` fields for more details |
| `rejection_reason` | string |  | The description of the rejection reason provided by the losing carrier. This field may be null if the number has not been rejected by the losing carrier. |
| `rejection_reason_code` | string |  | The code for the rejection reason provided by the losing carrier. This field may be null if the number has not been rejected by the losing carrier. |
| `status_last_time_updated_timestamp` | string |  | Timestamp indicating when the Port In Phone Number resource was last modified. |
| `external_porting_vendor_phone_number_id` | string |  |  |

## numbers.v1.porting_portability

| Field | Type | Required | Description |
|---|---|---|---|
| `phone_number` | string (phone-number) |  | The phone number which portability is to be checked. Phone numbers are in E.164 format (e.g. +16175551212). |
| `account_sid` | string |  | Account Sid that the phone number belongs to in Twilio. This is only returned for phone numbers that already exist in Twilio’s inventory and belong to your account or sub account. |
| `portable` | boolean |  | Boolean flag indicates if the phone number can be ported into Twilio through the Porting API or not. |
| `pin_and_account_number_required` | boolean |  | Indicates if the port in process will require a personal identification number (PIN) and an account number for this phone number. If this is true you will be required to submit both a PIN and account number from the losing carrier for this number when opening a port in request. These fields will be required in order to complete the port in process to Twilio. |
| `not_portable_reason` | string |  | Reason why the phone number cannot be ported into Twilio, `null` otherwise. |
| `not_portable_reason_code` | integer |  | The Portability Reason Code for the phone number if it cannot be ported into Twilio, `null` otherwise. |
| `number_type` | `porting_portability_enum_number_type` |  |  |
| `country` | string (iso-country-code) |  | Country the phone number belongs to. |
| `url` | string (uri) |  | This is the url of the request that you're trying to reach out to locate the resource. |

## numbers.v1.porting_webhook_configuration

| Field | Type | Required | Description |
|---|---|---|---|
| `url` | string (uri) |  | The URL of the webhook configuration request |
| `port_in_target_url` | string (uri) |  | The complete webhook url that will be called when a notification event for port in request or port in phone number happens |
| `port_out_target_url` | string (uri) |  | The complete webhook url that will be called when a notification event for a port out phone number happens. |
| `notifications_of` | array of string |  | A list to filter what notification events to receive for this account and its sub accounts. If it is an empty list, then it means that there are no filters for the notifications events to send in each webhook and all events will get sent. |

## numbers.v1.porting_webhook_configuration_delete

| Field | Type | Required | Description |
|---|---|---|---|
| `url` | string (uri) |  | The URL of the webhook configuration request |
| `webhook_type` | `porting_webhook_configuration_delete_enum_webhook_type` |  |  |

## numbers.v1.porting_webhook_configuration_fetch

| Field | Type | Required | Description |
|---|---|---|---|
| `url` | string (uri) |  | The URL of the webhook configuration request |
| `port_in_target_url` | string (uri) |  | The complete webhook url that will be called when a notification event for port in request or port in phone number happens |
| `port_out_target_url` | string (uri) |  | The complete webhook url that will be called when a notification event for a port out phone number happens. |
| `notifications_of` | array of string |  | A list to filter what notification events to receive for this account and its sub accounts. If it is an empty list, then it means that there are no filters for the notifications events to send in each webhook and all events will get sent. |
| `port_in_target_date_created` | string (date-time) |  | Creation date for the port in webhook configuration |
| `port_out_target_date_created` | string (date-time) |  | Creation date for the port out webhook configuration |

## numbers.v1.signing_request_configuration

| Field | Type | Required | Description |
|---|---|---|---|
| `logo_sid` | string |  | The SID of the document that includes the logo that will appear in the LOA. To upload documents follow the following guide: https://www.twilio.com/docs/phone-numbers/regulatory/getting-started/create-new-bundle-public-rest-apis#supporting-document-create |
| `friendly_name` | string |  | This is the string that you assigned as a friendly name for describing the creation of the configuration. |
| `product` | string |  | The product or service for which is requesting the signature. |
| `country` | string (iso-country-code) |  | The country ISO code to apply the configuration. |
| `email_subject` | string |  | Subject of the email that the end client will receive ex: “Twilio Hosting Request”, maximum length of 255 characters. |
| `email_message` | string |  | Content of the email that the end client will receive ex: “This is a Hosting request from Twilio, please check the document and sign it”, maximum length of 5,000 characters. |
| `url_redirection` | string |  | Url the end client will be redirected after signing a document. |
| `url` | string (uri) |  |  |

## numbers.v1.sms_verification

| Field | Type | Required | Description |
|---|---|---|---|
| `to` | string |  | The phone number being verified in E.164 format. |
| `verificationSid` | string |  | The unique SID of this verification resource. |
| `sendCodeAttempts` | array of object |  | An array of verification attempt objects. |

## numbers.v1.sms_verification_check

| Field | Type | Required | Description |
|---|---|---|---|
| `to` | string |  | The phone number that was verified in E.164 format. |
| `verificationSid` | string |  | The unique SID of this verification resource. |
| `status` | string |  | The status of the verification (pending, approved, canceled). |
| `callerIdSid` | string |  | The Caller ID SID created upon successful verification. |

## numbers.v1.sms_verification_check_request

| Field | Type | Required | Description |
|---|---|---|---|
| `to` | string | yes | The phone number being verified in E.164 format. |
| `verification_code` | string | yes | The 6 character verification code to check. |
| `friendly_name` | string |  | A human-readable name for the caller ID. |

## numbers.v1.sms_verification_request

| Field | Type | Required | Description |
|---|---|---|---|
| `to` | string | yes | The phone number to verify in E.164 format. |
| `locale` | string |  | The locale for the verification SMS message. |
| `friendly_name` | string |  | A human-readable name for the caller ID. |

## numbers.v1.voice_verification

| Field | Type | Required | Description |
|---|---|---|---|
| `accountSid` | string |  | The Account SID that owns this verification. |
| `phoneNumber` | string |  | The phone number being verified in E.164 format. |
| `friendlyName` | string |  | A human-readable name for this caller ID. |
| `validationCode` | string |  | The 6-digit validation code to be entered during the call. |
| `callSid` | string |  | The Call SID for the verification call. |

## numbers.v1.voice_verification_request

| Field | Type | Required | Description |
|---|---|---|---|
| `phone_number` | string | yes | The phone number to verify in E.164 format. |
| `friendly_name` | string |  | A human-readable name for the caller ID. |
| `custom_code` | string |  | A custom verification code to use instead of a generated one. |
| `call_delay` | string |  | Number of seconds to delay the verification call (0-60). |
| `status_callback` | string (uri) |  | URL to receive status callback events. |
| `status_callback_method` | string enum: HEAD, GET, POST, PATCH, PUT, DELETE |  | HTTP method for status callback requests. |
| `extension` | string |  | Phone extension to dial after connecting. |
| `custom_success_message` | string |  | Custom message to play after successful verification. |

## porting_portability_enum_number_type

The type of the requested phone number. One of `LOCAL`, `UNKNOWN`, `MOBILE`, `TOLL-FREE`.

Type: string enum: LOCAL, UNKNOWN, MOBILE, TOLL-FREE

## porting_webhook_configuration_delete_enum_webhook_type

The of the webhook type of the configuration to be deleted

Type: string enum: PORT_IN, PORT_OUT

