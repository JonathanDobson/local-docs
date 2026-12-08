# Twilio - Numbers 1.0.0 — NumbersV2AuthorizationDocument

## GET /v2/HostedNumber/AuthorizationDocuments/{Sid}

operationId: `FetchAuthorizationDocument`

Fetch a specific AuthorizationDocument.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this AuthorizationDocument. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `numbers.v2.authorization_document` |

## DELETE /v2/HostedNumber/AuthorizationDocuments/{Sid}

operationId: `DeleteAuthorizationDocument`

Cancel the AuthorizationDocument request.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this AuthorizationDocument. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v2/HostedNumber/AuthorizationDocuments

operationId: `ListAuthorizationDocument`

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

## POST /v2/HostedNumber/AuthorizationDocuments

operationId: `CreateAuthorizationDocument`

Create an AuthorizationDocument for authorizing the hosting of phone number capabilities on Twilio's platform.

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `AddressSid` | string | yes | A 34 character string that uniquely identifies the Address resource that is associated with this AuthorizationDocument. |
| `Email` | string | yes | Email that this AuthorizationDocument will be sent to for signing. |
| `ContactPhoneNumber` | string (phone-number) | yes | The contact phone number of the person authorized to sign the Authorization Document. |
| `HostedNumberOrderSids` | array of string | yes | A list of HostedNumberOrder sids that this AuthorizationDocument will authorize for hosting phone number capabilities on Twilio's platform. |
| `ContactTitle` | string |  | The title of the person authorized to sign the Authorization Document for this phone number. |
| `CcEmails` | array of string |  | Email recipients who will be informed when an Authorization Document has been sent and signed. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `numbers.v2.authorization_document` |
