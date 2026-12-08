# Twilio - Trusthub 1.0.0 — TrusthubV1ComplianceInquiries

## POST /v1/ComplianceInquiries/Customers/Initialize

operationId: `CreateComplianceInquiry`

Create a new Compliance Inquiry for the authenticated account. This is necessary to start a new embedded session.

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `NotificationEmail` | string |  | The email address that approval status updates will be sent to. If not specified, the email address associated with your primary customer profile will be used. |
| `ThemeSetId` | string |  | Theme id for styling the inquiry form. |
| `PrimaryProfileSid` | string |  | The unique SID identifier of the Primary Customer Profile that should be used as a parent. Only necessary when creating a secondary Customer Profile. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `trusthub.v1.compliance_inquiry` |

## POST /v1/ComplianceInquiries/Customers/{CustomerId}/Initialize

operationId: `UpdateComplianceInquiry`

Resume a specific Compliance Inquiry that has expired, or re-open a rejected Compliance Inquiry for editing.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `CustomerId` | path | string | yes | The unique CustomerId matching the Customer Profile/Compliance Inquiry that should be resumed or resubmitted. This value will have been returned by the initial Compliance Inquiry creation call. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `PrimaryProfileSid` | string | yes | The unique SID identifier of the Primary Customer Profile that should be used as a parent. Only necessary when creating a secondary Customer Profile. |
| `ThemeSetId` | string |  | Theme id for styling the inquiry form. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `trusthub.v1.compliance_inquiry` |
