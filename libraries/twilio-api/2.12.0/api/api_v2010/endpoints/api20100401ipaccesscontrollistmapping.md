# Twilio - Api 1.0.0 — Api20100401IpAccessControlListMapping

## GET /2010-04-01/Accounts/{AccountSid}/SIP/Domains/{DomainSid}/IpAccessControlListMappings/{Sid}.json

operationId: `FetchSipIpAccessControlListMapping`

Fetch an IpAccessControlListMapping resource.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The unique id of the Account that is responsible for this resource. |
| `DomainSid` | path | string | yes | A 34 character string that uniquely identifies the SIP domain. |
| `Sid` | path | string | yes | A 34 character string that uniquely identifies the resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.sip.sip_domain.sip_ip_access_control_list_mapping` |

## DELETE /2010-04-01/Accounts/{AccountSid}/SIP/Domains/{DomainSid}/IpAccessControlListMappings/{Sid}.json

operationId: `DeleteSipIpAccessControlListMapping`

Delete an IpAccessControlListMapping resource.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The unique id of the Account that is responsible for this resource. |
| `DomainSid` | path | string | yes | A 34 character string that uniquely identifies the SIP domain. |
| `Sid` | path | string | yes | A 34 character string that uniquely identifies the resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /2010-04-01/Accounts/{AccountSid}/SIP/Domains/{DomainSid}/IpAccessControlListMappings.json

operationId: `ListSipIpAccessControlListMapping`

Retrieve a list of IpAccessControlListMapping resources.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The unique id of the Account that is responsible for this resource. |
| `DomainSid` | path | string | yes | A 34 character string that uniquely identifies the SIP domain. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /2010-04-01/Accounts/{AccountSid}/SIP/Domains/{DomainSid}/IpAccessControlListMappings.json

operationId: `CreateSipIpAccessControlListMapping`

Create a new IpAccessControlListMapping resource.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The unique id of the Account that is responsible for this resource. |
| `DomainSid` | path | string | yes | A 34 character string that uniquely identifies the SIP domain. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `IpAccessControlListSid` | string | yes | The unique id of the IP access control list to map to the SIP domain. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `api.v2010.account.sip.sip_domain.sip_ip_access_control_list_mapping` |
