# Twilio - Api 1.0.0 — Api20100401CredentialList

## GET /2010-04-01/Accounts/{AccountSid}/SIP/CredentialLists.json

operationId: `ListSipCredentialList`

Get All Credential Lists

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The unique id of the Account that is responsible for this resource. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /2010-04-01/Accounts/{AccountSid}/SIP/CredentialLists.json

operationId: `CreateSipCredentialList`

Create a Credential List

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The unique id of the Account that is responsible for this resource. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes | A human readable descriptive text that describes the CredentialList, up to 64 characters long. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `api.v2010.account.sip.sip_credential_list` |

## GET /2010-04-01/Accounts/{AccountSid}/SIP/CredentialLists/{Sid}.json

operationId: `FetchSipCredentialList`

Get a Credential List

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The unique id of the Account that is responsible for this resource. |
| `Sid` | path | string | yes | The credential list Sid that uniquely identifies this resource |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.sip.sip_credential_list` |

## POST /2010-04-01/Accounts/{AccountSid}/SIP/CredentialLists/{Sid}.json

operationId: `UpdateSipCredentialList`

Update a Credential List

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The unique id of the Account that is responsible for this resource. |
| `Sid` | path | string | yes | The credential list Sid that uniquely identifies this resource |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes | A human readable descriptive text for a CredentialList, up to 64 characters long. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.sip.sip_credential_list` |

## DELETE /2010-04-01/Accounts/{AccountSid}/SIP/CredentialLists/{Sid}.json

operationId: `DeleteSipCredentialList`

Delete a Credential List

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The unique id of the Account that is responsible for this resource. |
| `Sid` | path | string | yes | The credential list Sid that uniquely identifies this resource |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
