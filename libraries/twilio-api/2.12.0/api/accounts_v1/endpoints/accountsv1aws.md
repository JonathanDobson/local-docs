# Twilio - Accounts 1.0.0 — AccountsV1Aws

## GET /v1/Credentials/AWS

operationId: `ListCredentialAws`

Retrieves a collection of AWS Credentials belonging to the account used to make the request

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Credentials/AWS

operationId: `CreateCredentialAws`

Create a new AWS Credential

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Credentials` | string | yes | A string that contains the AWS access credentials in the format `<AWS_ACCESS_KEY_ID>:<AWS_SECRET_ACCESS_KEY>`. For example, `AKIAIOSFODNN7EXAMPLE:wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY` |
| `FriendlyName` | string |  | A descriptive string that you create to describe the resource. It can be up to 64 characters long. |
| `AccountSid` | string |  | The SID of the Subaccount that this Credential should be associated with. Must be a valid Subaccount of the account issuing the request. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `accounts.v1.credential.credential_aws` |

## GET /v1/Credentials/AWS/{Sid}

operationId: `FetchCredentialAws`

Fetch the AWS credentials specified by the provided Credential Sid

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the AWS resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `accounts.v1.credential.credential_aws` |

## POST /v1/Credentials/AWS/{Sid}

operationId: `UpdateCredentialAws`

Modify the properties of a given Account

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the AWS resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | A descriptive string that you create to describe the resource. It can be up to 64 characters long. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `accounts.v1.credential.credential_aws` |

## DELETE /v1/Credentials/AWS/{Sid}

operationId: `DeleteCredentialAws`

Delete a Credential from your account

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the AWS resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
