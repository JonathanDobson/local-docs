# Twilio - Accounts 1.0.0 — AccountsV1PublicKey

## GET /v1/Credentials/PublicKeys

operationId: `ListCredentialPublicKey`

Retrieves a collection of Public Key Credentials belonging to the account used to make the request

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Credentials/PublicKeys

operationId: `CreateCredentialPublicKey`

Create a new Public Key Credential

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `PublicKey` | string | yes | A URL encoded representation of the public key. For example, `-----BEGIN PUBLIC KEY-----MIIBIjANB.pa9xQIDAQAB-----END PUBLIC KEY-----` |
| `FriendlyName` | string |  | A descriptive string that you create to describe the resource. It can be up to 64 characters long. |
| `AccountSid` | string |  | The SID of the Subaccount that this Credential should be associated with. Must be a valid Subaccount of the account issuing the request |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `accounts.v1.credential.credential_public_key` |

## GET /v1/Credentials/PublicKeys/{Sid}

operationId: `FetchCredentialPublicKey`

Fetch the public key specified by the provided Credential Sid

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the PublicKey resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `accounts.v1.credential.credential_public_key` |

## POST /v1/Credentials/PublicKeys/{Sid}

operationId: `UpdateCredentialPublicKey`

Modify the properties of a given Account

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the PublicKey resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | A descriptive string that you create to describe the resource. It can be up to 64 characters long. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `accounts.v1.credential.credential_public_key` |

## DELETE /v1/Credentials/PublicKeys/{Sid}

operationId: `DeleteCredentialPublicKey`

Delete a Credential from your account

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the PublicKey resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
