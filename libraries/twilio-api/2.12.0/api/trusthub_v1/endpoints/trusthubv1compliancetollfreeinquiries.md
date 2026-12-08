# Twilio - Trusthub 1.0.0 — TrusthubV1ComplianceTollfreeInquiries

## POST /v1/ComplianceInquiries/Tollfree/Initialize

operationId: `CreateComplianceTollfreeInquiry`

Create a new Compliance Tollfree Verification Inquiry for the authenticated account. This is necessary to start a new embedded session.

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `TollfreePhoneNumber` | string (phone-number) | yes | The Tollfree phone number to be verified |
| `NotificationEmail` | string | yes | The email address to receive the notification about the verification result. |
| `CustomerProfileSid` | string |  | The Customer Profile Sid associated with the Account. |
| `BusinessName` | string |  | The name of the business or organization using the Tollfree number. |
| `BusinessWebsite` | string |  | The website of the business or organization using the Tollfree number. |
| `UseCaseCategories` | array of string |  | The category of the use case for the Tollfree Number. List as many are applicable.. |
| `UseCaseSummary` | string |  | Use this to further explain how messaging is used by the business or organization. |
| `ProductionMessageSample` | string |  | An example of message content, i.e. a sample message. |
| `OptInImageUrls` | array of string |  | Link to an image that shows the opt-in workflow. Multiple images allowed and must be a publicly hosted URL. |
| `OptInType` | `compliance_tollfree_inquiry_enum_opt_in_type` |  |  |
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
| `BusinessContactPhone` | string (phone-number) |  | The phone number of the contact for the business or organization using the Tollfree number. |
| `ThemeSetId` | string |  | Theme id for styling the inquiry form. |
| `SkipMessagingUseCase` | boolean |  | Skip the messaging use case screen of the inquiry form. |
| `BusinessRegistrationNumber` | string |  | The Business Registration Number of the business or organization. |
| `BusinessRegistrationAuthority` | string |  | The Business Registration Authority of the business or organization. |
| `BusinessRegistrationCountry` | string |  | The Business Registration Country of the business or organization. |
| `BusinessType` | `compliance_tollfree_inquiry_enum_business_type` |  |  |
| `DoingBusinessAs` | string |  | Trade name, sub entity, or downstream business name of business being submitted for verification. |
| `OptInConfirmationMessage` | string |  | The confirmation message sent to users when they opt in to receive messages. |
| `HelpMessageSample` | string |  | A sample help message provided to users. |
| `PrivacyPolicyUrl` | string |  | The URL to the privacy policy for the business or organization. |
| `TermsAndConditionsUrl` | string |  | The URL to the terms and conditions for the business or organization. |
| `AgeGatedContent` | boolean |  | Indicates if the content is age gated. |
| `ExternalReferenceId` | string |  | A legally recognized business registration number. |
| `OptInKeywords` | array of string |  | List of keywords that users can text in to opt in to receive messages. |
| `VettingId` | string |  | Unique identifier for the created Vetting . |
| `VettingProvider` | string |  | Name of the vetting provider. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `trusthub.v1.compliance_tollfree_inquiry` |
