# Twilio - Api 1.0.0 — Api20100401AuthCallsIpAccessControlListMapping

## GET /2010-04-01/Accounts/{AccountSid}/SIP/Domains/{DomainSid}/Auth/Calls/IpAccessControlListMappings.json

operationId: `ListSipAuthCallsIpAccessControlListMapping`

Retrieve a list of IP Access Control List mappings belonging to the domain used in the request

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the IpAccessControlListMapping resources to read. |
| `DomainSid` | path | string | yes | The SID of the SIP domain that contains the resources to read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /2010-04-01/Accounts/{AccountSid}/SIP/Domains/{DomainSid}/Auth/Calls/IpAccessControlListMappings.json

operationId: `CreateSipAuthCallsIpAccessControlListMapping`

Create a new IP Access Control List mapping

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that will create the resource. |
| `DomainSid` | path | string | yes | The SID of the SIP domain that will contain the new resource. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `IpAccessControlListSid` | string | yes | The SID of the IpAccessControlList resource to map to the SIP domain. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `api.v2010.account.sip.sip_domain.sip_auth.sip_auth_calls.sip_auth_calls_ip_access_control_list_mapping` |

## GET /2010-04-01/Accounts/{AccountSid}/SIP/Domains/{DomainSid}/Auth/Calls/IpAccessControlListMappings/{Sid}.json

operationId: `FetchSipAuthCallsIpAccessControlListMapping`

Fetch a specific instance of an IP Access Control List mapping

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the IpAccessControlListMapping resource to fetch. |
| `DomainSid` | path | string | yes | The SID of the SIP domain that contains the resource to fetch. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the IpAccessControlListMapping resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.sip.sip_domain.sip_auth.sip_auth_calls.sip_auth_calls_ip_access_control_list_mapping` |

## DELETE /2010-04-01/Accounts/{AccountSid}/SIP/Domains/{DomainSid}/Auth/Calls/IpAccessControlListMappings/{Sid}.json

operationId: `DeleteSipAuthCallsIpAccessControlListMapping`

Delete an IP Access Control List mapping from the requested domain

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the IpAccessControlListMapping resources to delete. |
| `DomainSid` | path | string | yes | The SID of the SIP domain that contains the resources to delete. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the IpAccessControlListMapping resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
