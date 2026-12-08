# Twilio - Api 1.0.0 — Api20100401AuthRegistrationsCredentialListMapping

## GET /2010-04-01/Accounts/{AccountSid}/SIP/Domains/{DomainSid}/Auth/Registrations/CredentialListMappings.json

operationId: `ListSipAuthRegistrationsCredentialListMapping`

Retrieve a list of credential list mappings belonging to the domain used in the request

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the CredentialListMapping resources to read. |
| `DomainSid` | path | string | yes | The SID of the SIP domain that contains the resources to read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /2010-04-01/Accounts/{AccountSid}/SIP/Domains/{DomainSid}/Auth/Registrations/CredentialListMappings.json

operationId: `CreateSipAuthRegistrationsCredentialListMapping`

Create a new credential list mapping resource

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that will create the resource. |
| `DomainSid` | path | string | yes | The SID of the SIP domain that will contain the new resource. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `CredentialListSid` | string | yes | The SID of the CredentialList resource to map to the SIP domain. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `api.v2010.account.sip.sip_domain.sip_auth.sip_auth_registrations.sip_auth_registrations_credential_list_mapping` |

## GET /2010-04-01/Accounts/{AccountSid}/SIP/Domains/{DomainSid}/Auth/Registrations/CredentialListMappings/{Sid}.json

operationId: `FetchSipAuthRegistrationsCredentialListMapping`

Fetch a specific instance of a credential list mapping

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the CredentialListMapping resource to fetch. |
| `DomainSid` | path | string | yes | The SID of the SIP domain that contains the resource to fetch. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the CredentialListMapping resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.sip.sip_domain.sip_auth.sip_auth_registrations.sip_auth_registrations_credential_list_mapping` |

## DELETE /2010-04-01/Accounts/{AccountSid}/SIP/Domains/{DomainSid}/Auth/Registrations/CredentialListMappings/{Sid}.json

operationId: `DeleteSipAuthRegistrationsCredentialListMapping`

Delete a credential list mapping from the requested domain

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the CredentialListMapping resources to delete. |
| `DomainSid` | path | string | yes | The SID of the SIP domain that contains the resources to delete. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the CredentialListMapping resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
