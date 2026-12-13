# Twilio - Preview 1.0.0 — PreviewHostedNumbersDependentHostedNumberOrder

## GET /HostedNumbers/AuthorizationDocuments/{SigningDocumentSid}/DependentHostedNumberOrders

operationId: `ListHostedNumbersDependentHostedNumberOrder`

Retrieve a list of dependent HostedNumberOrders belonging to the AuthorizationDocument.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `SigningDocumentSid` | path | string | yes | A 34 character string that uniquely identifies the LOA document associated with this HostedNumberOrder. |
| `Status` | query | `dependent_hosted_number_order_enum_status` |  | Status of an instance resource. It can hold one of the values: 1. opened 2. signing, 3. signed LOA, 4. canceled, 5. failed. See the section entitled [Status Values](https://www.twilio.com/docs/phone-numbers/hosted-numbers/hosted-numbers-api/authorization-document-resource#status-values) for more information on each of these statuses. |
| `PhoneNumber` | query | string (phone-number) |  | An E164 formatted phone number hosted by this HostedNumberOrder. |
| `IncomingPhoneNumberSid` | query | string |  | A 34 character string that uniquely identifies the IncomingPhoneNumber resource created by this HostedNumberOrder. |
| `FriendlyName` | query | string |  | A human readable description of this resource, up to 64 characters. |
| `UniqueName` | query | string |  | Provides a unique and addressable name to be assigned to this HostedNumberOrder, assigned by the developer, to be optionally used in addition to SID. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
