# Twilio - Trusthub 1.0.0 — TrusthubV1ComplianceRegistrationInquiries

## POST /v1/ComplianceInquiries/Registration/RegulatoryCompliance/GB/Initialize

operationId: `CreateComplianceRegistration`

Create a new Compliance Registration Inquiry for the authenticated account. This is necessary to start a new embedded session.

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `EndUserType` | `compliance_registration_enum_end_user_type` | yes |  |
| `PhoneNumberType` | `compliance_registration_enum_phone_number_type` | yes |  |
| `BusinessIdentityType` | `compliance_registration_enum_business_identity_type` |  |  |
| `BusinessRegistrationAuthority` | `compliance_registration_enum_business_registration_authority` |  |  |
| `BusinessLegalName` | string |  | he name of the business or organization using the Tollfree number. |
| `NotificationEmail` | string |  | he email address to receive the notification about the verification result. |
| `AcceptedNotificationReceipt` | boolean |  | The email address to receive the notification about the verification result. |
| `BusinessRegistrationNumber` | string |  | Business registration number of the business |
| `BusinessWebsiteUrl` | string |  | The URL of the business website |
| `FriendlyName` | string |  | Friendly name for your business information |
| `AuthorizedRepresentative1FirstName` | string |  | First name of the authorized representative |
| `AuthorizedRepresentative1LastName` | string |  | Last name of the authorized representative |
| `AuthorizedRepresentative1Phone` | string |  | Phone number of the authorized representative |
| `AuthorizedRepresentative1Email` | string |  | Email address of the authorized representative |
| `AuthorizedRepresentative1DateOfBirth` | string |  | Birthdate of the authorized representative |
| `AddressStreet` | string |  | Street address of the business |
| `AddressStreetSecondary` | string |  | Street address of the business |
| `AddressCity` | string |  | City of the business |
| `AddressSubdivision` | string |  | State or province of the business |
| `AddressPostalCode` | string |  | Postal code of the business |
| `AddressCountryCode` | string |  | Country code of the business |
| `EmergencyAddressStreet` | string |  | Street address of the business |
| `EmergencyAddressStreetSecondary` | string |  | Street address of the business |
| `EmergencyAddressCity` | string |  | City of the business |
| `EmergencyAddressSubdivision` | string |  | State or province of the business |
| `EmergencyAddressPostalCode` | string |  | Postal code of the business |
| `EmergencyAddressCountryCode` | string |  | Country code of the business |
| `UseAddressAsEmergencyAddress` | boolean |  | Use the business address as the emergency address |
| `FileName` | string |  | The name of the verification document to upload |
| `File` | string |  | The verification document to upload |
| `FirstName` | string |  | The first name of the Individual User. |
| `LastName` | string |  | The last name of the Individual User. |
| `DateOfBirth` | string |  | The date of birth of the Individual User. |
| `IndividualEmail` | string |  | The email address of the Individual User. |
| `IndividualPhone` | string |  | The phone number of the Individual User. |
| `IsIsvEmbed` | boolean |  | Indicates if the inquiry is being started from an ISV embedded component. |
| `IsvRegisteringForSelfOrTenant` | string |  | Indicates if the isv registering for self or tenant. |
| `StatusCallbackUrl` | string |  | The url we call to inform you of bundle changes. |
| `ThemeSetId` | string |  | Theme id for styling the inquiry form. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `trusthub.v1.compliance_registration` |

## POST /v1/ComplianceInquiries/Registration/{RegistrationId}/RegulatoryCompliance/GB/Initialize

operationId: `UpdateComplianceRegistration`

Resume a specific Regulatory Compliance Inquiry that has expired, or re-open a rejected Compliance Inquiry for editing.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `RegistrationId` | path | string | yes | The unique RegistrationId matching the Regulatory Compliance Inquiry that should be resumed or resubmitted. This value will have been returned by the initial Regulatory Compliance Inquiry creation call. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `IsIsvEmbed` | boolean |  | Indicates if the inquiry is being started from an ISV embedded component. |
| `ThemeSetId` | string |  | Theme id for styling the inquiry form. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `trusthub.v1.compliance_registration` |
