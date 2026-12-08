# Twilio - Conversations 1.0.0 — ConversationsV1Credential

## GET /v1/Credentials

operationId: `ListCredential`

Retrieve a list of all push notification credentials on your account

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 100. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Credentials

operationId: `CreateCredential`

Add a new push notification credential to your account

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Type` | `credential_enum_push_type` | yes |  |
| `FriendlyName` | string |  | A descriptive string that you create to describe the new resource. It can be up to 64 characters long. |
| `Certificate` | string |  | [APN only] The URL encoded representation of the certificate. For example, `-----BEGIN CERTIFICATE----- MIIFnTCCBIWgAwIBAgIIAjy9H849+E8wDQYJKoZIhvcNAQEF.....A== -----END CERTIFICATE-----`. |
| `PrivateKey` | string |  | [APN only] The URL encoded representation of the private key. For example, `-----BEGIN RSA PRIVATE KEY----- MIIEpQIBAAKCAQEAuyf/lNrH9ck8DmNyo3fG... -----END RSA PRIVATE KEY-----`. |
| `Sandbox` | boolean |  | [APN only] Whether to send the credential to sandbox APNs. Can be `true` to send to sandbox APNs or `false` to send to production. |
| `ApiKey` | string |  | [GCM only] The API key for the project that was obtained from the Google Developer console for your GCM Service application credential. |
| `Secret` | string |  | [FCM only] The **Server key** of your project from the Firebase console, found under Settings / Cloud messaging. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `conversations.v1.credential` |

## GET /v1/Credentials/{Sid}

operationId: `FetchCredential`

Fetch a push notification credential from your account

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this resource. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.credential` |

## POST /v1/Credentials/{Sid}

operationId: `UpdateCredential`

Update an existing push notification credential on your account

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this resource. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Type` | `credential_enum_push_type` |  |  |
| `FriendlyName` | string |  | A descriptive string that you create to describe the new resource. It can be up to 64 characters long. |
| `Certificate` | string |  | [APN only] The URL encoded representation of the certificate. For example, `-----BEGIN CERTIFICATE----- MIIFnTCCBIWgAwIBAgIIAjy9H849+E8wDQYJKoZIhvcNAQEF.....A== -----END CERTIFICATE-----`. |
| `PrivateKey` | string |  | [APN only] The URL encoded representation of the private key. For example, `-----BEGIN RSA PRIVATE KEY----- MIIEpQIBAAKCAQEAuyf/lNrH9ck8DmNyo3fG... -----END RSA PRIVATE KEY-----`. |
| `Sandbox` | boolean |  | [APN only] Whether to send the credential to sandbox APNs. Can be `true` to send to sandbox APNs or `false` to send to production. |
| `ApiKey` | string |  | [GCM only] The API key for the project that was obtained from the Google Developer console for your GCM Service application credential. |
| `Secret` | string |  | [FCM only] The **Server key** of your project from the Firebase console, found under Settings / Cloud messaging. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.credential` |

## DELETE /v1/Credentials/{Sid}

operationId: `DeleteCredential`

Remove a push notification credential from your account

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this resource. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
