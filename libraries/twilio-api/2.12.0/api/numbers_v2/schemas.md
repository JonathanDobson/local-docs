# Twilio - Numbers 1.0.0 — schemas

## CountryRequirement

| Field | Type | Required | Description |
|---|---|---|---|
| `iso_country` | string | yes | Iso country code as per ISO 3166-1 alpha-2 standard |
| `registration_required` | boolean | yes | Whether Sender ID needs to be pre-registered for the country |
| `sla_in_days` | integer | yes | Twilio SLA for Sender Id Registration process in business days. For countries requiring dynamic registration, it will be set to 0. |
| `promotional_supported` | boolean |  | Whether promotional usage for Sender ID is supported |
| `promotional_sender_id_prefix` | string |  | Mandatory prefix string for Sender ID when used for promotional purpose in the country |
| `promotional_sender_id_suffix` | string |  | Mandatory suffix string for Sender ID when used for promotional purpose in the country |
| `pricing_scheme` | string |  | Represents pricing requirements for country with free-flowing string format |
| `documentation_url` | string |  | Represents public Twilio support URL which has information regarding the instructions and documents required for registration |
| `documentation_template_url` | string |  | Represents the Twilio public URL for documentation template required to be filled for the Sender ID registration |
| `document_type_machine_names` | array of string |  | List of document type machine names |
| `domestic_document_type_machine_names` | array of string |  | List of document type machine names for Domestic traffic reach |
| `international_document_type_machine_names` | array of string |  | List of document type machine names for International traffic reach |
| `sender_id_registration_rules` | string |  | Sender ID string rules for the country |
| `uso_enabled` | boolean |  | Whether USO (Unified Sender Onboarding) is enabled for this country |

## CountryRequirementList

List the Sender ID registration requirements for the countries supporting Sender ID

Type: array of `CountryRequirement`

## CreateRegistrationRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `global_hq_country` | string | yes | Global HQ country code (ISO 3166-1 alpha-2) |
| `target_country` | string | yes | Target country for sender ID registration |
| `message_purpose` | string enum: TRANSACTIONAL, PROMOTIONAL | yes | Purpose of SMS messages |
| `sender_id` | string | yes | Requested alphanumeric sender ID value |
| `business_identity` | string enum: DIRECT, ISV | yes | Business customer type |
| `is_subassigned` | boolean | yes | Whether sender ID will be subassigned to other accounts |
| `friendly_name` | string | yes | Human-readable name for the registration |
| `customer_profile_bundle_sid` | string |  | Bundle SID of customer's profile |
| `isv_opt_in_consent` | boolean |  | ISV opt-in consent flag. Defaults to true if not provided. Only rejected when explicitly set to false for ISV customers registering in Australia. |

## CreateRegistrationResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `bundle_sid` | string | yes | Bundle SID (same as bundle_sid in KYC Orchestration) |
| `inquiry_id` | string | yes | Persona inquiry ID |
| `inquiry_session_token` | string | yes | Persona session token for embedding Persona UI |

## CreateSenderIdRegistration

| Field | Type | Required | Description |
|---|---|---|---|
| `iso_countries` | array of string |  | List of Iso countries |
| `company_subsidiary` | boolean | yes | Whether registering on behalf of subsidiary |
| `business_profile_sid` | string |  | Business profile Bundle sid used for the application |
| `identity_sid` | string |  | Identity sid used for the application. It must be of IdentityType 'sender_id_customer_profile' |
| `address_sid` | string |  | Address sid used for the application |
| `purpose` | `SenderIdPurpose` | yes |  |

## CreateSenderIdRegistrationBundleInquiryResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `inquiry_id` | string |  | The unique identifier of the inquiry. |
| `inquiry_session_token` | string |  | The session token for the inquiry. |
| `application_sid` | string |  | The unique identifier of the Sender ID Registration Application. |
| `bundle_sid` | string |  | The Bundle SID associated with the inquiry. |

## CreateShortCodeApplicationBundleInquiryRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `application_sid` | string | yes | The unique identifier of the Short Code Application. |

## CreateShortCodeApplicationBundleInquiryResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `inquiry_id` | string |  | The unique identifier of the inquiry. |
| `inquiry_session_token` | string |  | The session token for the inquiry. |
| `application_sid` | string |  | The unique identifier of the Short Code Application. |
| `bundle_sid` | string |  | The Bundle SID associated with the inquiry. |

## CreateShortCodeApplicationRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `friendly_name` | string | yes | The friendly name for the short code application. |
| `iso_country` | string | yes | The ISO country code. |
| `business_information` | object | yes | Business information associated with the application. |
| `setup` | object | yes |  |

## CreateShortCodeApplicationResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique identifier of the Short Code Application. |
| `application_requirements_sid` | string |  | The Application Requirements SID. |
| `application_requirements_version` | integer |  | The version of the application requirements. |
| `account_sid` | string |  | The Account SID associated with the application. |
| `bundle_sid` | string |  | The Bundle SID for regulatory compliance. |
| `reviewer` | string |  | The reviewer of the application. |
| `zendesk_ticket_id` | string |  | The Zendesk ticket ID associated with the application. |
| `friendly_name` | string |  | The friendly name of the application. |
| `notification_emails` | array of string |  | The notification emails for the application. |
| `iso_country` | string |  | The ISO country code. |
| `state` | string enum: DRAFT, TWILIO_REVIEW, PENDING_PAYMENT, PAYMENT_FAILED, IN_PROVISIONING, PENDING_CARRIER, APPROVED, CORRECTIONS_NEEDED, CANCELED, ARCHIVED |  | The state of the application. |
| `setup` | object |  | Setup configuration for the application. |
| `business_information` | object |  | Business information associated with the application. |
| `user_sign_up` | object |  | User sign-up configuration for the application. |
| `compliance_keywords` | object |  | Compliance keywords for the application. |
| `content_examples` | object |  | Content examples for the application. |
| `sms_campaign_details` | object |  | SMS campaign details for the application. |
| `date_created` | string (date-time) |  | The date and time the application was created. |
| `date_updated` | string (date-time) |  | The date and time the application was last updated. |
| `created_by` | string |  | The identity of the user who created the application. |
| `updated_by` | string |  | The identity of the user who last updated the application. |

## PaginationMeta

| Field | Type | Required | Description |
|---|---|---|---|
| `previous_token` | string |  |  |
| `next_token` | string |  |  |

## ResumeInquiryResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `inquiry_id` | string | yes | Persona inquiry ID (existing or new) |
| `inquiry_session_token` | string | yes | Persona session token (always new, expires in 24 hours) |
| `bundle_sid` | string | yes | Bundle SID |

## SenderId

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string | yes | Account that owns the Sender ID. |
| `date_created` | string (date-time) | yes | The date and time when the Sender ID was created. |
| `date_updated` | string (date-time) | yes | The date and time when the Sender ID was last updated. |
| `sender_id` | string | yes | The alphanumeric sender ID. |
| `sid` | string | yes | The unique identifier of the Sender ID. |
| `mps` | integer | yes | Messages per second (throughput) for the Sender ID. |

## SenderIdComplianceStatus

Computed compliance status based on the associated regulatory bundle. COMPLIANT indicates no bundle is linked or the bundle information has not yet expired. NOT_COMPLIANT indicates that the bundle information is no longer valid and has expired.

Type: string enum: COMPLIANT, NOT_COMPLIANT

## SenderIdCountriesResponsePage

| Field | Type | Required | Description |
|---|---|---|---|
| `results` | array of `SenderIdCountry` |  | List of countries associated with the Sender ID. |
| `meta` | `PaginationMeta` |  |  |

## SenderIdCountry

| Field | Type | Required | Description |
|---|---|---|---|
| `routing_table_sid` | string | yes | The unique identifier of the Sender ID Country. |
| `iso_country` | string | yes | The ISO country code. |
| `date_created` | string (date-time) | yes | The date and time when the country routing table was created. |
| `date_updated` | string (date-time) | yes | The date and time when the country routing table was last updated. |
| `default` | boolean | yes | Indicates if this is the default routing table for the country. |
| `status` | string enum: LIVE, NOT_LIVE | yes | The status of the country for the sender Id |
| `status_override_info` | object |  | The override status of the country for the sender Id |
| `compliant_until_date` | string (date-time) |  | The date until which the sender ID country is compliant |
| `compliance_status` | `SenderIdComplianceStatus` |  |  |

## SenderIdPurpose

Purpose for using Sender ID

Type: string enum: TRANSACTIONAL, PROMOTIONAL

## SenderIdRegistration

| Field | Type | Required | Description |
|---|---|---|---|
| `application_sid` | string | yes | Sender ID Registration Application SID |
| `account_sid` | string | yes | Owning Account SID of the Sender ID |
| `status` | string enum: DRAFT, PENDING_REVIEW, IN_REVIEW, TWILIO_APPROVED, TWILIO_REJECTED | yes | Status of the Sender ID Registration Application |
| `registration_info` | array of object | yes | List of Sender ID Registration information |
| `purpose` | `SenderIdPurpose` |  |  |
| `company_subsidiary` | boolean |  | Whether registering on behalf of subsidiary |
| `emails_for_notification` | array of string | yes | List of emails to send Sender ID Application updates |

## SenderIdResponsePage

| Field | Type | Required | Description |
|---|---|---|---|
| `results` | array of `SenderId` |  | List of Sender IDs. |
| `meta` | `PaginationMeta` |  |  |

## SenderIdValidationFailure

| Field | Type | Required | Description |
|---|---|---|---|
| `error_code` | integer (int32) | yes | Associated error code with validation failure |
| `reason` | string | yes | Friendly description of error for validation failure |

## SenderIdValidationResult

| Field | Type | Required | Description |
|---|---|---|---|
| `iso_country` | string | yes | ISO 3166-1 alpha-2 standard Country Code |
| `purpose` | `SenderIdPurpose` | yes |  |
| `sender_id` | string | yes | Sender ID string |
| `failures` | array of `SenderIdValidationFailure` | yes | List of failures during the validation |

## ShortCodeApplication

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique identifier of the Short Code Application. |
| `application_requirements_sid` | string |  | The Application Requirements SID. |
| `application_requirements_version` | integer |  | The version of the application requirements. |
| `account_sid` | string |  | The Account SID associated with the application. |
| `bundle_sid` | string |  | The Bundle SID for regulatory compliance. |
| `reviewer` | string |  | The reviewer of the application. |
| `zendesk_ticket_id` | string |  | The Zendesk ticket ID associated with the application. |
| `friendly_name` | string |  | The friendly name of the application. |
| `notification_emails` | array of string |  | The notification emails for the application. |
| `iso_country` | string |  | The ISO country code. |
| `state` | string enum: DRAFT, TWILIO_REVIEW, PENDING_PAYMENT, PAYMENT_FAILED, IN_PROVISIONING, PENDING_CARRIER, APPROVED, CORRECTIONS_NEEDED, CANCELED, ARCHIVED |  | The state of the application. |
| `setup` | object |  | Setup configuration for the application. |
| `business_information` | object |  | Business information associated with the application. |
| `user_sign_up` | object |  | User sign-up configuration for the application. |
| `compliance_keywords` | object |  | Compliance keywords for the application. |
| `content_examples` | object |  | Content examples for the application. |
| `sms_campaign_details` | object |  | SMS campaign details for the application. |
| `date_created` | string (date-time) |  | The date and time the application was created. |
| `date_updated` | string (date-time) |  | The date and time the application was last updated. |
| `created_by` | string |  | The identity of the user who created the application. |
| `updated_by` | string |  | The identity of the user who last updated the application. |

## ShortCodeApplicationDocument

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique identifier of the document. |
| `document_type` | string enum: SC_LETTER_OF_AUTHORIZATION, CALL_TO_ACTION_OR_OPT_IN_MOCKUP, SMS_CAMPAIGN_TERMS_OF_SERVICE, SMS_PRIVACY_POLICY, MIGRATION_REQUEST_LETTER, SHORT_CODE_LEASE_RECEIPT, ADDITIONAL_SUPPORTING_DOCUMENTS_1, ADDITIONAL_SUPPORTING_DOCUMENTS_2, ADDITIONAL_SUPPORTING_DOCUMENTS_3, ADDITIONAL_SUPPORTING_DOCUMENTS_4, ADDITIONAL_SUPPORTING_DOCUMENTS_5, ADDITIONAL_SUPPORTING_DOCUMENTS_6 |  | The type of document. |
| `friendly_name` | string |  | The friendly name of the document. |

## ShortCodeApplicationResponsePage

| Field | Type | Required | Description |
|---|---|---|---|
| `total_elements` | integer (int64) |  |  |
| `total_pages` | integer (int64) |  |  |
| `current_page` | integer |  |  |
| `per_page` | integer |  |  |
| `has_next` | boolean |  |  |
| `has_prev` | boolean |  |  |
| `results` | array of `ShortCodeApplication` |  | List of Short Code Applications. |

## UpdateSenderIdCountryDefault

| Field | Type | Required | Description |
|---|---|---|---|
| `default` | boolean |  | Default Sender Id to use for replacement |

## ValidateSenderId

| Field | Type | Required | Description |
|---|---|---|---|
| `iso_country` | string | yes | ISO 3166-1 alpha-2 standard Country Code |
| `purpose` | `SenderIdPurpose` | yes |  |
| `sender_id` | string | yes | Sender ID string |

## authorization_document_enum_status

Status of an instance resource. It can hold one of the values: 1. opened 2. signing, 3. signed LOA, 4. canceled, 5. failed. See the section entitled [Status Values](https://www.twilio.com/docs/phone-numbers/hosted-numbers/hosted-numbers-api/authorization-document-resource#status-values) for more information on each of these statuses.

Type: string enum: opened, signing, signed, canceled, failed

## bulk_hosted_number_order_enum_request_status

A string that shows the status of the current Bulk Hosting request, it can vary between these values: 'QUEUED','IN_PROGRESS','PROCESSED'

Type: string enum: QUEUED, IN_PROGRESS, PROCESSED

## bundle_clone_enum_status

The verification status of the Bundle resource.

Type: string enum: draft, pending-review, in-review, twilio-rejected, twilio-approved, provisionally-approved

## bundle_copy_enum_end_user_type

Type: string enum: individual, business

## bundle_copy_enum_status

The verification status of the Bundle resource.

Type: string enum: draft, pending-review, in-review, twilio-rejected, twilio-approved, provisionally-approved

## bundle_enum_end_user_type

Type: string enum: individual, business

## bundle_enum_sort_by

Type: string enum: valid-until, date-updated

## bundle_enum_sort_direction

Type: string enum: ASC, DESC

## bundle_enum_status

The verification status of the Bundle resource.

Type: string enum: draft, pending-review, in-review, twilio-rejected, twilio-approved, provisionally-approved

## dependent_hosted_number_order_enum_status

Status of an instance resource. It can hold one of the values: 1. opened 2. signing, 3. signed LOA, 4. canceled, 5. failed. See the section entitled [Status Values](https://www.twilio.com/docs/phone-numbers/hosted-numbers/hosted-numbers-api/authorization-document-resource#status-values) for more information on each of these statuses.

Type: string enum: received, verified, pending-loa, carrier-processing, completed, failed, action-required

## end_user_enum_type

The type of end user of the Bundle resource - can be `individual` or `business`.

Type: string enum: individual, business

## evaluation_enum_status

The compliance status of the Evaluation resource.

Type: string enum: compliant, noncompliant

## hosted_number_order_enum_status

Status of this resource. It can hold one of the values: 1. Twilio Processing 2. Received, 3. Pending LOA, 4. Carrier Processing, 5. Completed, 6. Action Required, 7. Failed. See the [HostedNumberOrders Status Values](https://www.twilio.com/docs/phone-numbers/hosted-numbers/hosted-numbers-api/hosted-number-order-resource#status-values) section for more information on each of these statuses.

Type: string enum: twilio-processing, received, pending-verification, verified, pending-loa, carrier-processing, testing, completed, failed, action-required

## hosted_number_order_enum_verification_type

The method used to verify ownership of the number to be hosted. Can be: `phone-call` or `phone-bill` and the default is `phone-call`.

Type: string enum: phone-call

## numbers.v2.a2p_brand_sids

| Field | Type | Required | Description |
|---|---|---|---|
| `brandRegistrationSid` | string |  | Sid associated with campaign's brand |
| `externalBrandId` | string |  | The external brand identifier (e.g., TCR Brand ID) |

## numbers.v2.a2p_registration_details

| Field | Type | Required | Description |
|---|---|---|---|
| `accountSid` | string | yes | Account Sid that the phone number belongs to in Twilio. This is only returned for phone numbers that already exist in Twilio's inventory and belong to your account or sub account. |
| `phoneNumberSid` | string | yes | Phone Number SID for the requested phone number resource |
| `phoneNumber` | string | yes |  |
| `externalPhoneNumberStatus` | string | yes |  |
| `campaignSid` | string |  | Campaign Sid associated with the phone number |
| `messagingServiceSid` | string |  | Messaging Service Sid that the number is associated with |
| `externalCampaignId` | string |  | The identifier for a campaign in the registrar. Typically, this is the TCR Campaign Id. |
| `lastUpdated` | string (date-time) |  | The date and time when the A2P registration details were last updated |

## numbers.v2.a2p_registration_details_fetch

Single A2P registration details response including brand and campaign identifiers

| Field | Type | Required | Description |
|---|---|---|---|
| `accountSid` | string | yes | Account Sid that the phone number belongs to in Twilio. This is only returned for phone numbers that already exist in Twilio's inventory and belong to your account or sub account. |
| `phoneNumberSid` | string | yes | Phone Number SID for the requested phone number resource |
| `phoneNumber` | string | yes |  |
| `externalPhoneNumberStatus` | string | yes |  |
| `campaignSid` | string |  | Campaign Sid associated with the phone number |
| `messagingServiceSid` | string |  | Messaging Service Sid that the number is associated with |
| `externalCampaignId` | string |  | The identifier for a campaign in the registrar. Typically, this is the TCR Campaign Id. |
| `lastUpdated` | string (date-time) |  | The date and time when the A2P registration details were last updated |
| `brandRegistrationSid` | string |  | Sid associated with campaign's brand |
| `externalBrandId` | string |  | The external brand identifier (e.g., TCR Brand ID) |

## numbers.v2.address

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | A 34 character string that uniquely identifies this Address resource. |
| `account_sid` | string |  | The unique SID identifier of the Account. |
| `customer_name` | string |  | The name of the customer associated with this address. |
| `date_created` | string (date-time) |  | The date that this resource was created, given in RFC 2822 format. |
| `date_updated` | string (date-time) |  | The date that this resource was last updated, given in RFC 2822 format. |
| `emergency_enabled` | boolean |  | Whether this address is enabled for emergency services. |
| `friendly_name` | string |  | A human-readable description of this resource, up to 64 characters. |
| `iso_country` | string |  | The ISO country code of this address. |
| `locality` | string |  | The locality or city of this address. |
| `postal_code` | string |  | The postal code of this address. |
| `region` | string |  | The state or region of this address. |
| `source` | string |  | The source system that created this address. |
| `status` | string |  | The status of this address. |
| `street` | string |  | The street address. |
| `street_secondary` | string |  | The additional street address information. |
| `subresource_uris` | object |  | A list of related resources identified by their URIs. |
| `validated` | boolean |  | Whether this address has been validated. |
| `verified` | boolean |  | Whether this address has been verified. |

## numbers.v2.address_create

| Field | Type | Required | Description |
|---|---|---|---|
| `friendly_name` | string |  | A human-readable description of this resource, up to 64 characters. |
| `customer_name` | string |  | The name of the customer associated with this address. |
| `street` | string | yes | The street address. |
| `street_secondary` | string |  | The additional street address information. |
| `locality` | string |  | The locality or city of this address. |
| `region` | string |  | The state or region of this address. |
| `postal_code` | string |  | The postal code of this address. |
| `iso_country` | string | yes | The ISO country code of this address. |
| `source` | string |  | The source system that created this address. |
| `force_validation` | boolean |  | Whether to force validation of the address. |
| `bypass_validation` | boolean |  | Whether to bypass validation of the address. |
| `auto_correct_address` | boolean |  | Whether to automatically correct the address. |
| `emergency_enabled` | boolean |  | Whether this address is enabled for emergency services. |

## numbers.v2.address_list

| Field | Type | Required | Description |
|---|---|---|---|
| `addresses` | array of `numbers.v2.address` |  | List of address resources. |
| `paging` | object |  | Paging metadata for the list. |

## numbers.v2.authorization_document

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | A 34 character string that uniquely identifies this AuthorizationDocument. |
| `address_sid` | string |  | A 34 character string that uniquely identifies the Address resource that is associated with this AuthorizationDocument. |
| `status` | `authorization_document_enum_status` |  |  |
| `email` | string |  | Email that this AuthorizationDocument will be sent to for signing. |
| `cc_emails` | array of string |  | Email recipients who will be informed when an Authorization Document has been sent and signed. |
| `date_created` | string (date-time) |  | The date this resource was created, given as [GMT RFC 2822](http://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time) |  | The date that this resource was updated, given as [GMT RFC 2822](http://www.ietf.org/rfc/rfc2822.txt) format. |
| `url` | string (uri) |  |  |
| `links` | object (uri-map) |  |  |

## numbers.v2.authorization_document.dependent_hosted_number_order

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | A 34 character string that uniquely identifies this Authorization Document |
| `bulk_hosting_request_sid` | string |  | A 34 character string that uniquely identifies the bulk hosting request associated with this HostedNumberOrder. |
| `next_step` | string |  | The next step you need to take to complete the hosted number order and request it successfully. |
| `account_sid` | string |  | The unique SID identifier of the Account. |
| `incoming_phone_number_sid` | string |  | A 34 character string that uniquely identifies the IncomingPhoneNumber resource created by this HostedNumberOrder. |
| `address_sid` | string |  | A 34 character string that uniquely identifies the Address resource that represents the address of the owner of this phone number. |
| `signing_document_sid` | string |  | A 34 character string that uniquely identifies the LOA document associated with this HostedNumberOrder. |
| `phone_number` | string (phone-number) |  | An E164 formatted phone number hosted by this HostedNumberOrder. |
| `capabilities` | object (phone-number-capabilities) |  | A mapping of capabilities this hosted phone number will have enabled on Twilio's platform. |
| `friendly_name` | string |  | A human readable description of this resource, up to 128 characters. |
| `status` | `dependent_hosted_number_order_enum_status` |  |  |
| `failure_reason` | string |  | A message that explains why a hosted_number_order went to status "action-required" |
| `date_created` | string (date-time) |  | The date this resource was created, given as [GMT RFC 2822](http://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time) |  | The date that this resource was updated, given as [GMT RFC 2822](http://www.ietf.org/rfc/rfc2822.txt) format. |
| `email` | string |  | Email of the owner of this phone number that is being hosted. |
| `cc_emails` | array of string |  | Email recipients who will be informed when an Authorization Document has been sent and signed |
| `contact_title` | string |  | The title of the person authorized to sign the Authorization Document for this phone number. |
| `contact_phone_number` | string (phone-number) |  | The contact phone number of the person authorized to sign the Authorization Document. |

## numbers.v2.bulk_hosted_number_order

| Field | Type | Required | Description |
|---|---|---|---|
| `bulk_hosting_sid` | string |  | A 34 character string that uniquely identifies this BulkHostedNumberOrder. |
| `request_status` | `bulk_hosted_number_order_enum_request_status` |  |  |
| `friendly_name` | string |  | A 128 character string that is a human-readable text that describes this resource. |
| `notification_email` | string |  | Email address used for send notifications about this Bulk hosted number request. |
| `date_created` | string (date-time) |  | The date this resource was created, given as [GMT RFC 2822](http://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_completed` | string (date-time) |  | The date that this resource was completed, given as [GMT RFC 2822](http://www.ietf.org/rfc/rfc2822.txt) format. |
| `url` | string (uri) |  | The URL of this BulkHostedNumberOrder resource. |
| `total_count` | integer |  | The total count of phone numbers in this Bulk hosting request. |
| `results` | array of |  | Contains a list of all the individual hosting orders and their information, for this Bulk request. Each result object is grouped by its order status. To see a complete list of order status, please check 'https://www.twilio.com/docs/phone-numbers/hosted-numbers/hosted-numbers-api/hosted-number-order-resource#status-values'. |

## numbers.v2.bundle_clone

| Field | Type | Required | Description |
|---|---|---|---|
| `bundle_sid` | string |  | The unique string that we created to identify the Bundle resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Bundle resource. |
| `regulation_sid` | string |  | The unique string of a regulation that is associated to the Bundle resource. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `status` | `bundle_clone_enum_status` |  |  |
| `valid_until` | string (date-time) |  | The date and time in GMT in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format when the resource will be valid until. |
| `email` | string |  | The email address that will receive updates when the Bundle resource changes status. |
| `status_callback` | string (uri) |  | The URL we call to inform your application of status changes. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The URL of this resource. |

## numbers.v2.caller_id

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique SID of this Caller ID resource. |
| `accountSid` | string |  | The Account SID that owns this Caller ID. |
| `phoneNumber` | string |  | The phone number in E.164 format. |
| `friendlyName` | string |  | A human-readable name for this caller ID. |
| `dateCreated` | string |  | The date this resource was created. |
| `dateUpdated` | string |  | The date this resource was last updated. |

## numbers.v2.caller_id_update_request

| Field | Type | Required | Description |
|---|---|---|---|
| `friendly_name` | string |  | A human-readable name for this caller ID. |

## numbers.v2.hosted_number_order

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | A 34 character string that uniquely identifies this HostedNumberOrder. |
| `account_sid` | string |  | A 34 character string that uniquely identifies the account. |
| `incoming_phone_number_sid` | string |  | A 34 character string that uniquely identifies the [IncomingPhoneNumber](https://www.twilio.com/docs/phone-numbers/api/incomingphonenumber-resource) resource that represents the phone number being hosted. |
| `address_sid` | string |  | A 34 character string that uniquely identifies the Address resource that represents the address of the owner of this phone number. |
| `signing_document_sid` | string |  | A 34 character string that uniquely identifies the [Authorization Document](https://www.twilio.com/docs/phone-numbers/hosted-numbers/hosted-numbers-api/authorization-document-resource) the user needs to sign. |
| `phone_number` | string (phone-number) |  | Phone number to be hosted. This must be in [E.164](https://en.wikipedia.org/wiki/E.164) format, e.g., +16175551212 |
| `capabilities` | object (phone-number-capabilities) |  | Set of booleans describing the capabilities hosted on Twilio's platform. SMS is currently only supported. |
| `friendly_name` | string |  | A 128 character string that is a human-readable text that describes this resource. |
| `status` | `hosted_number_order_enum_status` |  |  |
| `failure_reason` | string |  | A message that explains why a hosted_number_order went to status "action-required" |
| `date_created` | string (date-time) |  | The date this resource was created, given as [GMT RFC 2822](http://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time) |  | The date that this resource was updated, given as [GMT RFC 2822](http://www.ietf.org/rfc/rfc2822.txt) format. |
| `email` | string |  | Email of the owner of this phone number that is being hosted. |
| `cc_emails` | array of string |  | A list of emails that LOA document for this HostedNumberOrder will be carbon copied to. |
| `url` | string (uri) |  | The URL of this HostedNumberOrder. |
| `contact_title` | string |  | The title of the person authorized to sign the Authorization Document for this phone number. |
| `contact_phone_number` | string (phone-number) |  | The contact phone number of the person authorized to sign the Authorization Document. |
| `bulk_hosting_request_sid` | string |  | A 34 character string that uniquely identifies the bulk hosting request associated with this HostedNumberOrder. |
| `next_step` | string |  | The next step you need to take to complete the hosted number order and request it successfully. |
| `verification_attempts` | integer |  | The number of attempts made to verify ownership via a call for the hosted phone number. |
| `verification_call_sids` | array of string |  | The Call SIDs that identify the calls placed to verify ownership. |
| `verification_call_delay` | integer |  | The number of seconds to wait before initiating the ownership verification call. Can be a value between 0 and 60, inclusive. |
| `verification_call_extension` | string |  | The numerical extension to dial when making the ownership verification call. |
| `verification_code` | string |  | The digits the user must pass in the ownership verification call. |
| `verification_type` | `hosted_number_order_enum_verification_type` |  |  |

## numbers.v2.regulatory_compliance

Type: object

## numbers.v2.regulatory_compliance.bundle

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Bundle resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Bundle resource. |
| `regulation_sid` | string |  | The unique string of a regulation that is associated to the Bundle resource. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `status` | `bundle_enum_status` |  |  |
| `valid_until` | string (date-time) |  | The date and time in GMT in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format when the resource will be valid until. |
| `email` | string |  | The email address that will receive updates when the Bundle resource changes status. |
| `status_callback` | string (uri) |  | The URL we call to inform your application of status changes. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the Bundle resource. |
| `links` | object (uri-map) |  | The URLs of the Assigned Items of the Bundle resource. |

## numbers.v2.regulatory_compliance.bundle.bundle_copy

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Bundle resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Bundle resource. |
| `regulation_sid` | string |  | The unique string of a regulation that is associated to the Bundle resource. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `status` | `bundle_copy_enum_status` |  |  |
| `valid_until` | string (date-time) |  | The date and time in GMT in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format when the resource will be valid until. |
| `email` | string |  | The email address that will receive updates when the Bundle resource changes status. |
| `status_callback` | string (uri) |  | The URL we call to inform your application of status changes. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |

## numbers.v2.regulatory_compliance.bundle.evaluation

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that identifies the Evaluation resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Bundle resource. |
| `regulation_sid` | string |  | The unique string of a regulation that is associated to the Bundle resource. |
| `bundle_sid` | string |  | The unique string that we created to identify the Bundle resource. |
| `status` | `evaluation_enum_status` |  |  |
| `results` | array of |  | The results of the Evaluation which includes the valid and invalid attributes. |
| `date_created` | string (date-time) |  |  |
| `url` | string (uri) |  |  |

## numbers.v2.regulatory_compliance.bundle.item_assignment

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Item Assignment resource. |
| `bundle_sid` | string |  | The unique string that we created to identify the Bundle resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Item Assignment resource. |
| `object_sid` | string |  | The SID of an object bag that holds information of the different items. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the Identity resource. |

## numbers.v2.regulatory_compliance.bundle.replace_items

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Bundle resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Bundle resource. |
| `regulation_sid` | string |  | The unique string of a regulation that is associated to the Bundle resource. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `status` | `replace_items_enum_status` |  |  |
| `valid_until` | string (date-time) |  | The date and time in GMT in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format when the resource will be valid until. |
| `email` | string |  | The email address that will receive updates when the Bundle resource changes status. |
| `status_callback` | string (uri) |  | The URL we call to inform your application of status changes. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |

## numbers.v2.regulatory_compliance.end_user

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string created by Twilio to identify the End User resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the End User resource. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `type` | `end_user_enum_type` |  |  |
| `attributes` | object |  | The set of parameters that are the attributes of the End Users resource which are listed in the End User Types. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the End User resource. |

## numbers.v2.regulatory_compliance.end_user_type

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that identifies the End-User Type resource. |
| `friendly_name` | string |  | A human-readable description that is assigned to describe the End-User Type resource. Examples can include first name, last name, email, business name, etc |
| `machine_name` | string |  | A machine-readable description of the End-User Type resource. Examples can include first_name, last_name, email, business_name, etc. |
| `fields` | array of |  | The required information for creating an End-User. The required fields will change as regulatory needs change and will differ for businesses and individuals. |
| `url` | string (uri) |  | The absolute URL of the End-User Type resource. |

## numbers.v2.regulatory_compliance.regulation

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that identifies the Regulation resource. |
| `friendly_name` | string |  | A human-readable description that is assigned to describe the Regulation resource. Examples can include Germany: Mobile - Business. |
| `iso_country` | string |  | The ISO country code of the phone number's country. |
| `number_type` | string |  | The type of phone number restricted by the regulatory requirement. For example, Germany mobile phone numbers provisioned by businesses require a business name with commercial register proof from the Handelsregisterauszug and a proof of address from Handelsregisterauszug or a trade license by Gewerbeanmeldung. |
| `end_user_type` | `regulation_enum_end_user_type` |  |  |
| `requirements` | object |  | The SID of an object that holds the regulatory information of the phone number country, phone number type, and end user type. |
| `url` | string (uri) |  | The absolute URL of the Regulation resource. |

## numbers.v2.regulatory_compliance.supporting_document

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string created by Twilio to identify the Supporting Document resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Document resource. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `mime_type` | string |  | The image type uploaded in the Supporting Document container. |
| `status` | `supporting_document_enum_status` |  |  |
| `failure_reason` | string |  | The failure reason of the Supporting Document Resource. |
| `errors` | array of |  | A list of errors that occurred during the registering RC Bundle |
| `type` | string |  | The type of the Supporting Document. |
| `attributes` | object |  | The set of parameters that are the attributes of the Supporting Documents resource which are listed in the Supporting Document Types. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the Supporting Document resource. |

## numbers.v2.regulatory_compliance.supporting_document_type

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that identifies the Supporting Document Type resource. |
| `friendly_name` | string |  | A human-readable description of the Supporting Document Type resource. |
| `machine_name` | string |  | The machine-readable description of the Supporting Document Type resource. |
| `fields` | array of |  | The required information for creating a Supporting Document. The required fields will change as regulatory needs change and will differ for businesses and individuals. |
| `url` | string (uri) |  | The absolute URL of the Supporting Document Type resource. |

## regulation_enum_end_user_type

The type of End User the regulation requires - can be `individual` or `business`.

Type: string enum: individual, business

## replace_items_enum_end_user_type

Type: string enum: individual, business

## replace_items_enum_status

The verification status of the Bundle resource.

Type: string enum: draft, pending-review, in-review, twilio-rejected, twilio-approved, provisionally-approved

## supporting_document_enum_status

The verification status of the Supporting Document resource.

Type: string enum: draft, pending-review, rejected, approved, expired, provisionally-approved

