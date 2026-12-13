# Twilio - Trusthub 1.0.0 — schemas

## compliance_registration_enum_business_identity_type

The type of business identity.  Can be `direct customer` or `ISV`.

Type: string enum: direct_customer, isv_reseller_or_partner, unknown

## compliance_registration_enum_business_registration_authority

The authority that registered the business

Type: string enum: UK:CRN, US:EIN, CA:CBN, AU:ACN, Other

## compliance_registration_enum_end_user_type

The type of End User the regulation requires - can be `Individual` or `Business`.

Type: string enum: Individual, Business

## compliance_registration_enum_phone_number_type

The type of phone number of the Bundle's ownership request.  Can be `local`, `mobile`, `national`, or `toll-free`.

Type: string enum: local, national, mobile, toll-free

## compliance_tollfree_inquiry_enum_business_type

Type of Business.

Type: string enum: PRIVATE_PROFIT, PUBLIC_PROFIT, NON_PROFIT, SOLE_PROPRIETOR, GOVERNMENT

## compliance_tollfree_inquiry_enum_opt_in_type

Describe how a user opts-in to text messages.

Type: string enum: VERBAL, WEB_FORM, PAPER_FORM, VIA_TEXT, MOBILE_QR_CODE

## compliance_tollfree_inquiry_enum_status

Type: string enum: PENDING_REVIEW, IN_REVIEW, TWILIO_APPROVED, TWILIO_REJECTED

## customer_profile_enum_end_user_type

Type: string enum: individual, business

## customer_profile_enum_status

The verification status of the Customer-Profile resource.

Type: string enum: draft, pending-review, in-review, twilio-rejected, twilio-approved

## customer_profile_evaluation_enum_status

The compliance status of the Evaluation resource.

Type: string enum: compliant, noncompliant

## policies_enum_end_user_type

Type: string enum: individual, business

## supporting_document_enum_status

The verification status of the Supporting Document resource.

Type: string enum: DRAFT, PENDING_REVIEW, REJECTED, APPROVED, EXPIRED, PROVISIONALLY_APPROVED

## trust_product_enum_end_user_type

Type: string enum: individual, business

## trust_product_enum_status

The verification status of the Trust Product resource.

Type: string enum: draft, pending-review, in-review, twilio-rejected, twilio-approved

## trust_product_evaluation_enum_status

The compliance status of the Evaluation resource.

Type: string enum: compliant, noncompliant

## trusthub.v1.a2p_brand_registration_request

| Field | Type | Required | Description |
|---|---|---|---|
| `brandType` | string enum: STANDARD, SOLE_PROPRIETOR | yes | The type of brand being registered. |
| `themeSetId` | string |  | Theme ID for styling the inquiry form. |
| `friendlyName` | string |  | A human-readable name for the brand registration. |
| `notificationEmail` | string (email) | yes | The email address to receive notifications about the registration. |
| `businessName` | string |  | The legal name of the business. |
| `businessRegistrationAuthority` | string |  | The authority with which the business is registered. The value is validated by the service; see the Twilio docs for accepted values. |
| `businessRegistrationNumber` | string |  | The business registration number (e.g., EIN, CBN, ACN). Maximum 21 characters. |
| `businessIndustry` | string |  | The industry of the business. The value is validated by the service; see the Twilio docs for accepted values. |
| `businessWebsite` | string (uri) |  | The business website URL (must use https://). |
| `businessType` | string |  | The type of business entity. The value is validated by the service; see the Twilio docs for accepted values. |
| `businessStockSymbol` | string |  | The stock symbol for publicly traded companies. |
| `businessStockExchange` | string |  | The stock exchange where the business is listed. The value is validated by the service; see the Twilio docs for accepted values. |
| `businessTaxExemptStatus` | string |  | Nonprofit/political organization tax-exempt status per the U.S. tax code (e.g. 501c3, 501c1, 527). A value of 527 (political organization) requires a Campaign Verify token in brandExternalVettingToken. The value is validated by the service; see the Twilio docs for accepted values. |
| `brandExternalVettingToken` | string |  | Campaign Verify token for externally vetted brands. |
| `businessStreetAddress` | string |  | The street address of the business. |
| `businessStreetAddress2` | string |  | Additional street address information. |
| `businessCity` | string |  | The city of the business. |
| `businessStateProvinceRegion` | string |  | The state, province, or region of the business. |
| `businessPostalCode` | string |  | The postal code of the business. |
| `businessCountry` | string |  | The two-letter ISO country code of the business. |
| `businessContactFirstName` | string |  | The first name of the business contact. |
| `businessContactLastName` | string |  | The last name of the business contact. |
| `businessContactEmail` | string (email) |  | The email address of the business contact. |
| `businessContactPhone` | string (phone-number) |  | The phone number of the business contact in E.164 format. |
| `authorizedContactVerificationEmail` | string (email) |  | The email address for authorized contact verification. |
| `authorizedContactMobilePhoneNumberE164` | string (phone-number) |  | The mobile phone number for authorized contact in E.164 format. |
| `isTest` | boolean |  | Whether this is a test brand registration. |
| `skipAutomaticSecVet` | boolean |  | Whether to skip automatic secondary vetting. |

## trusthub.v1.a2p_campaign_registration_request

| Field | Type | Required | Description |
|---|---|---|---|
| `a2pBrandRegistrationSid` | string | yes | The legacy Twilio A2P Brand SID (BN-prefixed) for the brand this campaign is registered under. This is a different identifier from the `id` returned by the Initialize Brand endpoint (which is formatted as `tri1.us1.account.AC.../registration.BU...`). Retrieve the BN brand SID via [GET /v1/a2p/BrandRegistrations/{Sid}](https://www.twilio.com/docs/messaging/api/brand-registration-resource) on `messaging.twilio.com`. This field keeps the legacy Sid name because it carries a legacy Twilio SID (BN prefix) from messaging.twilio.com. |
| `messagingServiceSid` | string |  | The SID of the Messaging Service. This field keeps the legacy Sid name because it carries a legacy Twilio SID (MG prefix) from messaging.twilio.com. |
| `themeSetId` | string |  | Theme ID for styling the inquiry form. |
| `useCaseCategories` | array of string |  | The categories of the messaging use case. The value is validated by the service; see the Twilio docs for accepted values. |
| `useCaseDescription` | string |  | A description of the messaging use case. |
| `useCaseSampleMessage1` | string |  | A sample message for the use case. |
| `useCaseSampleMessage2` | string |  | A second sample message for the use case. |
| `useCaseSampleMessage3` | string |  | A third sample message for the use case. |
| `useCaseSampleMessage4` | string |  | A fourth sample message for the use case. |
| `useCaseSampleMessage5` | string |  | A fifth sample message for the use case. |
| `useCaseOptInTypes` | array of string |  | The opt-in methods for the use case. The value is validated by the service; see the Twilio docs for accepted values. |
| `useCaseOptInDescription` | string |  | A description of the opt-in process. |
| `hasEmbeddedLinks` | boolean |  | Whether messages will contain embedded links. |
| `hasEmbeddedPhone` | boolean |  | Whether messages will contain embedded phone numbers. |
| `embeddedUrlSample` | string (uri) |  | A sample URL that will be embedded in messages (must use https://). |
| `directLending` | boolean |  | Whether the campaign involves direct lending. |
| `ageGated` | boolean |  | Whether the content is age-gated. |
| `privacyPolicyUrl` | string (uri) |  | The URL to the privacy policy. |
| `termsAndConditionsUrl` | string (uri) |  | The URL to the terms and conditions. |
| `optInKeywords` | array of string |  | Keywords users can text to opt in. |
| `optInMessageSample` | string |  | A sample opt-in confirmation message. |
| `optOutKeywords` | array of string |  | Keywords users can text to opt out. |
| `optOutMessageSample` | string |  | A sample opt-out confirmation message. |
| `helpKeywords` | array of string |  | Keywords users can text for help. |
| `helpMessageSample` | string |  | A sample help message. |

## trusthub.v1.a2p_embedded_session

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | The unique A2P Brand or Campaign Registration identifier, formatted as `tri1.us1.account.AC.../registration.BU...`. |
| `sessionId` | string | yes | The Persona inquiry ID used to start the embedded compliance session. |
| `sessionToken` | string | yes | The Persona session token for embedding the compliance UI. Expires in 24 hours. |

## trusthub.v1.compliance_inquiry

| Field | Type | Required | Description |
|---|---|---|---|
| `inquiry_id` | string |  | The unique ID used to start an embedded compliance registration session. |
| `inquiry_session_token` | string |  | The session token used to start an embedded compliance registration session. |
| `customer_id` | string |  | The CustomerID matching the Customer Profile that should be resumed or resubmitted for editing. |
| `url` | string (uri) |  | The URL of this resource. |

## trusthub.v1.compliance_registration

| Field | Type | Required | Description |
|---|---|---|---|
| `inquiry_id` | string |  | The unique ID used to start an embedded compliance registration session. |
| `inquiry_session_token` | string |  | The session token used to start an embedded compliance registration session. |
| `registration_id` | string |  | The RegistrationId matching the Registration Profile that should be resumed or resubmitted for editing. |
| `url` | string (uri) |  | The URL of this resource. |

## trusthub.v1.compliance_tollfree_inquiry

| Field | Type | Required | Description |
|---|---|---|---|
| `inquiry_id` | string |  | The unique ID used to start an embedded compliance registration session. |
| `inquiry_session_token` | string |  | The session token used to start an embedded compliance registration session. |
| `registration_id` | string |  | The TolfreeId matching the Tollfree Profile that should be resumed or resubmitted for editing. |
| `url` | string (uri) |  | The URL of this resource. |

## trusthub.v1.customer_profile

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Customer-Profile resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Customer-Profile resource. |
| `policy_sid` | string |  | The unique string of a policy that is associated to the Customer-Profile resource. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `status` | `customer_profile_enum_status` |  |  |
| `valid_until` | string (date-time) |  | The date and time in GMT in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format when the resource will be valid until. |
| `email` | string |  | The email address that will receive updates when the Customer-Profile resource changes status. |
| `status_callback` | string (uri) |  | The URL we call to inform your application of status changes. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the Customer-Profile resource. |
| `links` | object (uri-map) |  | The URLs of the Assigned Items of the Customer-Profile resource. |
| `errors` | array of |  | The error codes associated with the rejection of the Customer-Profile. |

## trusthub.v1.customer_profile.customer_profile_channel_endpoint_assignment

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Item Assignment resource. |
| `customer_profile_sid` | string |  | The unique string that we created to identify the CustomerProfile resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Item Assignment resource. |
| `channel_endpoint_type` | string |  | The type of channel endpoint. eg: phone-number |
| `channel_endpoint_sid` | string |  | The SID of an channel endpoint |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the Identity resource. |

## trusthub.v1.customer_profile.customer_profile_entity_assignment

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Item Assignment resource. |
| `customer_profile_sid` | string |  | The unique string that we created to identify the CustomerProfile resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Item Assignment resource. |
| `object_sid` | string |  | The SID of an object bag that holds information of the different items. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the Identity resource. |

## trusthub.v1.customer_profile.customer_profile_evaluation

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that identifies the Evaluation resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the customer_profile resource. |
| `policy_sid` | string |  | The unique string of a policy that is associated to the customer_profile resource. |
| `customer_profile_sid` | string |  | The unique string that we created to identify the customer_profile resource. |
| `status` | `customer_profile_evaluation_enum_status` |  |  |
| `results` | array of |  | The results of the Evaluation which includes the valid and invalid attributes. |
| `date_created` | string (date-time) |  |  |
| `url` | string (uri) |  |  |

## trusthub.v1.customer_profile_provisional_copy

| Field | Type | Required | Description |
|---|---|---|---|
| `customer_profile_sid` | string |  | The unique SID identifier of the Customer Profile. |
| `account_sid` | string |  | The unique SID identifier of the Account. |
| `policy_sid` | string |  | The unique string of a policy that is associated to the Customer-Profile resource. |
| `friendly_name` | string |  | A human readable description of this resource, up to 64 characters. |
| `status` | string |  | The verification status of the Customer-Profile resource. |
| `email` | string |  | The email address that will receive updates when the Customer-Profile resource changes status. |
| `status_callback` | string (uri) |  | The URL we call to inform your application of status changes. |
| `valid_until` | string (date-time) |  | The date and time in GMT in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format when the resource will be valid until. |
| `date_created` | string (date-time) |  | The date that this Customer Profiles Provisional Copy was created, given in ISO 8601 format. |
| `date_updated` | string (date-time) |  | The date that this Customer Profiles Provisional Copy was updated, given in ISO 8601 format. |
| `url` | string (uri) |  | The URL of this resource. |

## trusthub.v1.end_user

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string created by Twilio to identify the End User resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the End User resource. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `type` | string |  | The type of end user of the Bundle resource - can be `individual` or `business`. |
| `attributes` | object |  | The set of parameters that are the attributes of the End Users resource which are listed in the End User Types. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the End User resource. |

## trusthub.v1.end_user_type

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that identifies the End-User Type resource. |
| `friendly_name` | string |  | A human-readable description that is assigned to describe the End-User Type resource. Examples can include first name, last name, email, business name, etc |
| `machine_name` | string |  | A machine-readable description of the End-User Type resource. Examples can include first_name, last_name, email, business_name, etc. |
| `fields` | array of |  | The required information for creating an End-User. The required fields will change as regulatory needs change and will differ for businesses and individuals. |
| `url` | string (uri) |  | The absolute URL of the End-User Type resource. |

## trusthub.v1.policies

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that identifies the Policy resource. |
| `friendly_name` | string |  | A human-readable description that is assigned to describe the Policy resource. Examples can include Primary Customer profile policy |
| `requirements` | object |  | The SID of an object that holds the policy information |
| `url` | string (uri) |  | The absolute URL of the Policy resource. |

## trusthub.v1.supporting_document

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string created by Twilio to identify the Supporting Document resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Document resource. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `mime_type` | string |  | The image type uploaded in the Supporting Document container. |
| `status` | `supporting_document_enum_status` |  |  |
| `type` | string |  | The type of the Supporting Document. |
| `attributes` | object |  | The set of parameters that are the attributes of the Supporting Documents resource which are listed in the Supporting Document Types. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the Supporting Document resource. |

## trusthub.v1.supporting_document_type

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that identifies the Supporting Document Type resource. |
| `friendly_name` | string |  | A human-readable description of the Supporting Document Type resource. |
| `machine_name` | string |  | The machine-readable description of the Supporting Document Type resource. |
| `fields` | array of |  | The required information for creating a Supporting Document. The required fields will change as regulatory needs change and will differ for businesses and individuals. |
| `url` | string (uri) |  | The absolute URL of the Supporting Document Type resource. |

## trusthub.v1.trust_product

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Trust Product resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Trust Product resource. |
| `policy_sid` | string |  | The unique string of the policy that is associated with the Trust Product resource. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `status` | `trust_product_enum_status` |  |  |
| `valid_until` | string (date-time) |  | The date and time in GMT in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format until which the resource will be valid. |
| `email` | string |  | The email address that will receive updates when the Trust Product resource changes status. |
| `status_callback` | string (uri) |  | The URL we call to inform your application of status changes. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the Trust Product resource. |
| `links` | object (uri-map) |  | The URLs of the Assigned Items of the Trust Product resource. |
| `errors` | array of |  | The error codes associated with the rejection of the Trust Product. |

## trusthub.v1.trust_product.trust_product_channel_endpoint_assignment

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Item Assignment resource. |
| `trust_product_sid` | string |  | The unique string that we created to identify the CustomerProfile resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Item Assignment resource. |
| `channel_endpoint_type` | string |  | The type of channel endpoint. eg: phone-number |
| `channel_endpoint_sid` | string |  | The SID of an channel endpoint |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the Identity resource. |

## trusthub.v1.trust_product.trust_product_entity_assignment

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Item Assignment resource. |
| `trust_product_sid` | string |  | The unique string that we created to identify the TrustProduct resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Item Assignment resource. |
| `object_sid` | string |  | The SID of an object bag that holds information of the different items. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the Identity resource. |

## trusthub.v1.trust_product.trust_product_evaluation

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that identifies the Evaluation resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the trust_product resource. |
| `policy_sid` | string |  | The unique string of a policy that is associated to the trust_product resource. |
| `trust_product_sid` | string |  | The unique string that we created to identify the trust_product resource. |
| `status` | `trust_product_evaluation_enum_status` |  |  |
| `results` | array of |  | The results of the Evaluation which includes the valid and invalid attributes. |
| `date_created` | string (date-time) |  |  |
| `url` | string (uri) |  |  |

## trusthub.v1.trust_product_provisional_copy

| Field | Type | Required | Description |
|---|---|---|---|
| `trust_product_sid` | string |  | The unique SID identifier of the Trust Product. |
| `account_sid` | string |  | The unique SID identifier of the Account. |
| `policy_sid` | string |  | The unique SID identifier of the Policy. |
| `friendly_name` | string |  | A human readable description of this resource, up to 64 characters. |
| `status` | string |  | The verification status of the Customer-Profile resource. |
| `email` | string |  | The email address that will receive updates when the trust product resource changes status. |
| `status_callback` | string (uri) |  | The URL we call to inform your application of status changes. |
| `valid_until` | string (date-time) |  | The date and time in GMT in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format when the resource will be valid until. |
| `date_created` | string (date-time) |  | The date that this Trust Products Provisional Copy was created, given in ISO 8601 format. |
| `date_updated` | string (date-time) |  | The date that this Trust Products Provisional Copy was updated, given in ISO 8601 format. |
| `url` | string (uri) |  | The URL of this resource. |

