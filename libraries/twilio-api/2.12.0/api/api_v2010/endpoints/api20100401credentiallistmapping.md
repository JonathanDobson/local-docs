# Twilio - Api 1.0.0 — Api20100401CredentialListMapping

## GET /2010-04-01/Accounts/{AccountSid}/SIP/Domains/{DomainSid}/CredentialListMappings.json

operationId: `ListSipCredentialListMapping`

Read multiple CredentialListMapping resources from an account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The unique id of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this resource. |
| `DomainSid` | path | string | yes | A 34 character string that uniquely identifies the SIP Domain that includes the resource to read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /2010-04-01/Accounts/{AccountSid}/SIP/Domains/{DomainSid}/CredentialListMappings.json

operationId: `CreateSipCredentialListMapping`

Create a CredentialListMapping resource for an account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The unique id of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this resource. |
| `DomainSid` | path | string | yes | A 34 character string that uniquely identifies the SIP Domain for which the CredentialList resource will be mapped. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `CredentialListSid` | string | yes | A 34 character string that uniquely identifies the CredentialList resource to map to the SIP domain. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `api.v2010.account.sip.sip_domain.sip_credential_list_mapping` |

## GET /2010-04-01/Accounts/{AccountSid}/SIP/Domains/{DomainSid}/CredentialListMappings/{Sid}.json

operationId: `FetchSipCredentialListMapping`

Fetch a single CredentialListMapping resource from an account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The unique id of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this resource. |
| `DomainSid` | path | string | yes | A 34 character string that uniquely identifies the SIP Domain that includes the resource to fetch. |
| `Sid` | path | string | yes | A 34 character string that uniquely identifies the resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.sip.sip_domain.sip_credential_list_mapping` |

## DELETE /2010-04-01/Accounts/{AccountSid}/SIP/Domains/{DomainSid}/CredentialListMappings/{Sid}.json

operationId: `DeleteSipCredentialListMapping`

Delete a CredentialListMapping resource from an account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The unique id of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this resource. |
| `DomainSid` | path | string | yes | A 34 character string that uniquely identifies the SIP Domain that includes the resource to delete. |
| `Sid` | path | string | yes | A 34 character string that uniquely identifies the resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
