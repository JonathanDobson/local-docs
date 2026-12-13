# Twilio - Api 1.0.0 — Api20100401Credential

## GET /2010-04-01/Accounts/{AccountSid}/SIP/CredentialLists/{CredentialListSid}/Credentials.json

operationId: `ListSipCredential`

Retrieve a list of credentials.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The unique id of the Account that is responsible for this resource. |
| `CredentialListSid` | path | string | yes | The unique id that identifies the credential list that contains the desired credentials. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /2010-04-01/Accounts/{AccountSid}/SIP/CredentialLists/{CredentialListSid}/Credentials.json

operationId: `CreateSipCredential`

Create a new credential resource.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The unique id of the Account that is responsible for this resource. |
| `CredentialListSid` | path | string | yes | The unique id that identifies the credential list to include the created credential. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Username` | string | yes | The username that will be passed when authenticating SIP requests. The username should be sent in response to Twilio's challenge of the initial INVITE. It can be up to 32 characters long. |
| `Password` | string | yes | The password that the username will use when authenticating SIP requests. The password must be a minimum of 12 characters, contain at least 1 digit, and have mixed case. (eg `IWasAtSignal2018`) |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `api.v2010.account.sip.sip_credential_list.sip_credential` |

## GET /2010-04-01/Accounts/{AccountSid}/SIP/CredentialLists/{CredentialListSid}/Credentials/{Sid}.json

operationId: `FetchSipCredential`

Fetch a single credential.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The unique id of the Account that is responsible for this resource. |
| `CredentialListSid` | path | string | yes | The unique id that identifies the credential list that contains the desired credential. |
| `Sid` | path | string | yes | The unique id that identifies the resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.sip.sip_credential_list.sip_credential` |

## POST /2010-04-01/Accounts/{AccountSid}/SIP/CredentialLists/{CredentialListSid}/Credentials/{Sid}.json

operationId: `UpdateSipCredential`

Update a credential resource.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The unique id of the Account that is responsible for this resource. |
| `CredentialListSid` | path | string | yes | The unique id that identifies the credential list that includes this credential. |
| `Sid` | path | string | yes | The unique id that identifies the resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Password` | string |  | The password that the username will use when authenticating SIP requests. The password must be a minimum of 12 characters, contain at least 1 digit, and have mixed case. (eg `IWasAtSignal2018`) |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.sip.sip_credential_list.sip_credential` |

## DELETE /2010-04-01/Accounts/{AccountSid}/SIP/CredentialLists/{CredentialListSid}/Credentials/{Sid}.json

operationId: `DeleteSipCredential`

Delete a credential resource.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The unique id of the Account that is responsible for this resource. |
| `CredentialListSid` | path | string | yes | The unique id that identifies the credential list that contains the desired credentials. |
| `Sid` | path | string | yes | The unique id that identifies the resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
