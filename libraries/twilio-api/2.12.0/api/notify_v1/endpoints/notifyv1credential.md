# Twilio - Notify 1.0.0 — NotifyV1Credential

## GET /v1/Credentials

operationId: `ListCredential`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Credentials

operationId: `CreateCredential`

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Type` | `credential_enum_push_service` | yes |  |
| `FriendlyName` | string |  | A descriptive string that you create to describe the resource. It can be up to 64 characters long. |
| `Certificate` | string |  | [APN only] The URL-encoded representation of the certificate. Strip everything outside of the headers, e.g. `-----BEGIN CERTIFICATE-----MIIFnTCCBIWgAwIBAgIIAjy9H849+E8wDQYJKoZIhvcNAQEFBQAwgZYxCzAJBgNV.....A==-----END CERTIFICATE-----` |
| `PrivateKey` | string |  | [APN only] The URL-encoded representation of the private key. Strip everything outside of the headers, e.g. `-----BEGIN RSA PRIVATE KEY-----MIIEpQIBAAKCAQEAuyf/lNrH9ck8DmNyo3fGgvCI1l9s+cmBY3WIz+cUDqmxiieR\n.-----END RSA PRIVATE KEY-----` |
| `Sandbox` | boolean |  | [APN only] Whether to send the credential to sandbox APNs. Can be `true` to send to sandbox APNs or `false` to send to production. |
| `ApiKey` | string |  | [GCM only] The `Server key` of your project from Firebase console under Settings / Cloud messaging. |
| `Secret` | string |  | [FCM only] The `Server key` of your project from Firebase console under Settings / Cloud messaging. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `notify.v1.credential` |

## GET /v1/Credentials/{Sid}

operationId: `FetchCredential`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Credential resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `notify.v1.credential` |

## POST /v1/Credentials/{Sid}

operationId: `UpdateCredential`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Credential resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | A descriptive string that you create to describe the resource. It can be up to 64 characters long. |
| `Certificate` | string |  | [APN only] The URL-encoded representation of the certificate. Strip everything outside of the headers, e.g. `-----BEGIN CERTIFICATE-----MIIFnTCCBIWgAwIBAgIIAjy9H849+E8wDQYJKoZIhvcNAQEFBQAwgZYxCzAJBgNV.....A==-----END CERTIFICATE-----` |
| `PrivateKey` | string |  | [APN only] The URL-encoded representation of the private key. Strip everything outside of the headers, e.g. `-----BEGIN RSA PRIVATE KEY-----MIIEpQIBAAKCAQEAuyf/lNrH9ck8DmNyo3fGgvCI1l9s+cmBY3WIz+cUDqmxiieR\n.-----END RSA PRIVATE KEY-----` |
| `Sandbox` | boolean |  | [APN only] Whether to send the credential to sandbox APNs. Can be `true` to send to sandbox APNs or `false` to send to production. |
| `ApiKey` | string |  | [GCM only] The `Server key` of your project from Firebase console under Settings / Cloud messaging. |
| `Secret` | string |  | [FCM only] The `Server key` of your project from Firebase console under Settings / Cloud messaging. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `notify.v1.credential` |

## DELETE /v1/Credentials/{Sid}

operationId: `DeleteCredential`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Credential resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
