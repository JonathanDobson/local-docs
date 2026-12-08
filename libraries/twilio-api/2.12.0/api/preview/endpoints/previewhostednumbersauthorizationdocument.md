# Twilio - Preview 1.0.0 — PreviewHostedNumbersAuthorizationDocument

## GET /HostedNumbers/AuthorizationDocuments/{Sid}

operationId: `FetchHostedNumbersAuthorizationDocument`

Fetch a specific AuthorizationDocument.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this AuthorizationDocument. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `preview.hosted_numbers.authorization_document` |

## POST /HostedNumbers/AuthorizationDocuments/{Sid}

operationId: `UpdateHostedNumbersAuthorizationDocument`

Updates a specific AuthorizationDocument.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this AuthorizationDocument. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `HostedNumberOrderSids` | array of string |  | A list of HostedNumberOrder sids that this AuthorizationDocument will authorize for hosting phone number capabilities on Twilio's platform. |
| `AddressSid` | string |  | A 34 character string that uniquely identifies the Address resource that is associated with this AuthorizationDocument. |
| `Email` | string |  | Email that this AuthorizationDocument will be sent to for signing. |
| `CcEmails` | array of string |  | Email recipients who will be informed when an Authorization Document has been sent and signed |
| `Status` | `authorization_document_enum_status` |  |  |
| `ContactTitle` | string |  | The title of the person authorized to sign the Authorization Document for this phone number. |
| `ContactPhoneNumber` | string |  | The contact phone number of the person authorized to sign the Authorization Document. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `preview.hosted_numbers.authorization_document` |

## DELETE /HostedNumbers/AuthorizationDocuments/{Sid}

operationId: `DeleteAuthorizationDocumentRequest`

Delete the AuthorizationDocument and remove any associations with HostedNumberOrders.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the AuthorizationDocument resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /HostedNumbers/AuthorizationDocuments

operationId: `ListHostedNumbersAuthorizationDocument`

Retrieve a list of AuthorizationDocuments belonging to the account initiating the request.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Email` | query | string |  | Email that this AuthorizationDocument will be sent to for signing. |
| `Status` | query | `authorization_document_enum_status` |  | Status of an instance resource. It can hold one of the values: 1. opened 2. signing, 3. signed LOA, 4. canceled, 5. failed. See the section entitled [Status Values](https://www.twilio.com/docs/phone-numbers/hosted-numbers/hosted-numbers-api/authorization-document-resource#status-values) for more information on each of these statuses. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /HostedNumbers/AuthorizationDocuments

operationId: `CreateHostedNumbersAuthorizationDocument`

Create an AuthorizationDocument for authorizing the hosting of phone number capabilities on Twilio's platform.

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `HostedNumberOrderSids` | array of string | yes | A list of HostedNumberOrder sids that this AuthorizationDocument will authorize for hosting phone number capabilities on Twilio's platform. |
| `AddressSid` | string | yes | A 34 character string that uniquely identifies the Address resource that is associated with this AuthorizationDocument. |
| `Email` | string | yes | Email that this AuthorizationDocument will be sent to for signing. |
| `ContactTitle` | string | yes | The title of the person authorized to sign the Authorization Document for this phone number. |
| `ContactPhoneNumber` | string | yes | The contact phone number of the person authorized to sign the Authorization Document. |
| `CcEmails` | array of string |  | Email recipients who will be informed when an Authorization Document has been sent and signed. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `preview.hosted_numbers.authorization_document` |
