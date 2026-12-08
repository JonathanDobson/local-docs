# Twilio - Messaging 1.0.0 — MessagingV1TollfreeVerification

## GET /v1/Tollfree/Verifications/{Sid}

operationId: `FetchTollfreeVerification`

Retrieve a tollfree verification

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | A unique string identifying a Tollfree Verification. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `messaging.v1.tollfree_verification` |

## POST /v1/Tollfree/Verifications/{Sid}

operationId: `UpdateTollfreeVerification`

Edit a tollfree verification

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The unique string to identify Tollfree Verification. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `BusinessName` | string |  | The name of the business or organization using the Tollfree number. |
| `BusinessWebsite` | string |  | The website of the business or organization using the Tollfree number. |
| `NotificationEmail` | string |  | The email address to receive the notification about the verification result. . |
| `UseCaseCategories` | `tollfree_verification_enum_use_case_categories` |  |  |
| `UseCaseSummary` | string |  | Use this to further explain how messaging is used by the business or organization. |
| `ProductionMessageSample` | string |  | An example of message content, i.e. a sample message. |
| `OptInImageUrls` | array of string |  | Link to an image that shows the opt-in workflow. Multiple images allowed and must be a publicly hosted URL. |
| `OptInType` | `tollfree_verification_enum_opt_in_type` |  |  |
| `MessageVolume` | string |  | Estimate monthly volume of messages from the Tollfree Number. |
| `BusinessStreetAddress` | string |  | The address of the business or organization using the Tollfree number. |
| `BusinessStreetAddress2` | string |  | The address of the business or organization using the Tollfree number. |
| `BusinessCity` | string |  | The city of the business or organization using the Tollfree number. |
| `BusinessStateProvinceRegion` | string |  | The state/province/region of the business or organization using the Tollfree number. |
| `BusinessPostalCode` | string |  | The postal code of the business or organization using the Tollfree number. |
| `BusinessCountry` | string |  | The country of the business or organization using the Tollfree number. |
| `AdditionalInformation` | string |  | Additional information to be provided for verification. |
| `BusinessContactFirstName` | string |  | The first name of the contact for the business or organization using the Tollfree number. |
| `BusinessContactLastName` | string |  | The last name of the contact for the business or organization using the Tollfree number. |
| `BusinessContactEmail` | string |  | The email address of the contact for the business or organization using the Tollfree number. |
| `BusinessContactPhone` | string (phone-number) |  | The E.164 formatted phone number of the contact for the business or organization using the Tollfree number. |
| `EditReason` | string |  | Describe why the verification is being edited. If the verification was rejected because of a technical issue, such as the website being down, and the issue has been resolved this parameter should be set to something similar to 'Website fixed'. |
| `BusinessRegistrationNumber` | string |  | A legally recognized business registration number |
| `BusinessRegistrationAuthority` | `tollfree_verification_enum_business_registration_authority` |  |  |
| `BusinessRegistrationCountry` | string |  | Country business is registered in |
| `BusinessType` | `tollfree_verification_enum_business_type` |  |  |
| `BusinessRegistrationPhoneNumber` | string |  | The E.164 formatted number associated with the business. |
| `DoingBusinessAs` | string |  | Trade name, sub entity, or downstream business name of business being submitted for verification |
| `OptInConfirmationMessage` | string |  | The confirmation message sent to users when they opt in to receive messages. |
| `HelpMessageSample` | string |  | A sample help message provided to users. |
| `PrivacyPolicyUrl` | string |  | The URL to the privacy policy for the business or organization. |
| `TermsAndConditionsUrl` | string |  | The URL to the terms and conditions for the business or organization. |
| `AgeGatedContent` | boolean |  | Indicates if the content is age gated. |
| `OptInKeywords` | array of string |  | List of keywords that users can text in to opt in to receive messages. |
| `VettingProvider` | `tollfree_verification_enum_vetting_provider` |  |  |
| `VettingId` | string |  | The unique ID of the vetting |

| Response | Description | Body |
|---|---|---|
| 202 | Accepted | `messaging.v1.tollfree_verification` |

## DELETE /v1/Tollfree/Verifications/{Sid}

operationId: `DeleteTollfreeVerification`

Delete a tollfree verification

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The unique string to identify Tollfree Verification. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Tollfree/Verifications

operationId: `ListTollfreeVerification`

List tollfree verifications

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `TollfreePhoneNumberSid` | query | string |  | The SID of the Phone Number associated with the Tollfree Verification. |
| `Status` | query | `tollfree_verification_enum_status` |  | The compliance status of the Tollfree Verification record. |
| `ExternalReferenceId` | query | string |  | Customer supplied reference id for the Tollfree Verification record. |
| `IncludeSubAccounts` | query | boolean |  | Whether to include Tollfree Verifications from sub accounts in list response. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |
| `TrustProductSid` | query | array of string |  | The trust product sids / tollfree bundle sids of tollfree verifications |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Tollfree/Verifications

operationId: `CreateTollfreeVerification`

Create a tollfree verification

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `BusinessName` | string | yes | The name of the business or organization using the Tollfree number. |
| `BusinessWebsite` | string | yes | The website of the business or organization using the Tollfree number. |
| `NotificationEmail` | string | yes | The email address to receive the notification about the verification result. . |
| `UseCaseCategories` | `tollfree_verification_enum_use_case_categories` | yes |  |
| `UseCaseSummary` | string | yes | Use this to further explain how messaging is used by the business or organization. |
| `ProductionMessageSample` | string | yes | An example of message content, i.e. a sample message. |
| `OptInImageUrls` | array of string | yes | Link to an image that shows the opt-in workflow. Multiple images allowed and must be a publicly hosted URL. |
| `OptInType` | `tollfree_verification_enum_opt_in_type` | yes |  |
| `MessageVolume` | string | yes | Estimate monthly volume of messages from the Tollfree Number. |
| `TollfreePhoneNumberSid` | string | yes | The SID of the Phone Number associated with the Tollfree Verification. |
| `CustomerProfileSid` | string |  | Customer's Profile Bundle BundleSid. |
| `BusinessStreetAddress` | string |  | The address of the business or organization using the Tollfree number. |
| `BusinessStreetAddress2` | string |  | The address of the business or organization using the Tollfree number. |
| `BusinessCity` | string |  | The city of the business or organization using the Tollfree number. |
| `BusinessStateProvinceRegion` | string |  | The state/province/region of the business or organization using the Tollfree number. |
| `BusinessPostalCode` | string |  | The postal code of the business or organization using the Tollfree number. |
| `BusinessCountry` | string |  | The country of the business or organization using the Tollfree number. |
| `AdditionalInformation` | string |  | Additional information to be provided for verification. |
| `BusinessContactFirstName` | string |  | The first name of the contact for the business or organization using the Tollfree number. |
| `BusinessContactLastName` | string |  | The last name of the contact for the business or organization using the Tollfree number. |
| `BusinessContactEmail` | string |  | The email address of the contact for the business or organization using the Tollfree number. |
| `BusinessContactPhone` | string (phone-number) |  | The E.164 formatted phone number of the contact for the business or organization using the Tollfree number. |
| `ExternalReferenceId` | string |  | An optional external reference ID supplied by customer and echoed back on status retrieval. |
| `BusinessRegistrationNumber` | string |  | A legally recognized business registration number. Required for all business types except SOLE_PROPRIETOR. |
| `BusinessRegistrationAuthority` | `tollfree_verification_enum_business_registration_authority` |  |  |
| `BusinessRegistrationCountry` | string |  | The country where the business is registered. Required for all business types except SOLE_PROPRIETOR. |
| `BusinessType` | `tollfree_verification_enum_business_type` |  |  |
| `BusinessRegistrationPhoneNumber` | string |  | The E.164 formatted number associated with the business. |
| `DoingBusinessAs` | string |  | Trade name, sub entity, or downstream business name of business being submitted for verification |
| `OptInConfirmationMessage` | string |  | The confirmation message sent to users when they opt in to receive messages. |
| `HelpMessageSample` | string |  | A sample help message provided to users. |
| `PrivacyPolicyUrl` | string |  | The URL to the privacy policy for the business or organization. |
| `TermsAndConditionsUrl` | string |  | The URL to the terms and conditions for the business or organization. |
| `AgeGatedContent` | boolean |  | Indicates if the content is age gated. |
| `OptInKeywords` | array of string |  | List of keywords that users can text in to opt in to receive messages. |
| `VettingProvider` | `tollfree_verification_enum_vetting_provider` |  |  |
| `VettingId` | string |  | The unique ID of the vetting |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `messaging.v1.tollfree_verification` |
