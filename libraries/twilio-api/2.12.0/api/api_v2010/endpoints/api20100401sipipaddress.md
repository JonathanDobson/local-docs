# Twilio - Api 1.0.0 — Api20100401SipIpAddress

## GET /2010-04-01/Accounts/{AccountSid}/SIP/IpAccessControlLists/{IpAccessControlListSid}/IpAddresses.json

operationId: `ListSipIpAddress`

Read multiple IpAddress resources.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The unique id of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this resource. |
| `IpAccessControlListSid` | path | string | yes | The IpAccessControlList Sid that identifies the IpAddress resources to read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /2010-04-01/Accounts/{AccountSid}/SIP/IpAccessControlLists/{IpAccessControlListSid}/IpAddresses.json

operationId: `CreateSipIpAddress`

Create a new IpAddress resource.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The unique id of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this resource. |
| `IpAccessControlListSid` | path | string | yes | The IpAccessControlList Sid with which to associate the created IpAddress resource. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes | A human readable descriptive text for this resource, up to 255 characters long. |
| `IpAddress` | string | yes | An IP address in dotted decimal notation from which you want to accept traffic. Any SIP requests from this IP address will be allowed by Twilio. IPv4 only supported today. |
| `CidrPrefixLength` | integer |  | An integer representing the length of the CIDR prefix to use with this IP address when accepting traffic. By default the entire IP address is used. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `api.v2010.account.sip.sip_ip_access_control_list.sip_ip_address` |

## GET /2010-04-01/Accounts/{AccountSid}/SIP/IpAccessControlLists/{IpAccessControlListSid}/IpAddresses/{Sid}.json

operationId: `FetchSipIpAddress`

Read one IpAddress resource.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The unique id of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this resource. |
| `IpAccessControlListSid` | path | string | yes | The IpAccessControlList Sid that identifies the IpAddress resources to fetch. |
| `Sid` | path | string | yes | A 34 character string that uniquely identifies the IpAddress resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.sip.sip_ip_access_control_list.sip_ip_address` |

## POST /2010-04-01/Accounts/{AccountSid}/SIP/IpAccessControlLists/{IpAccessControlListSid}/IpAddresses/{Sid}.json

operationId: `UpdateSipIpAddress`

Update an IpAddress resource.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The unique id of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this resource. |
| `IpAccessControlListSid` | path | string | yes | The IpAccessControlList Sid that identifies the IpAddress resources to update. |
| `Sid` | path | string | yes | A 34 character string that identifies the IpAddress resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `IpAddress` | string |  | An IP address in dotted decimal notation from which you want to accept traffic. Any SIP requests from this IP address will be allowed by Twilio. IPv4 only supported today. |
| `FriendlyName` | string |  | A human readable descriptive text for this resource, up to 255 characters long. |
| `CidrPrefixLength` | integer |  | An integer representing the length of the CIDR prefix to use with this IP address when accepting traffic. By default the entire IP address is used. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.sip.sip_ip_access_control_list.sip_ip_address` |

## DELETE /2010-04-01/Accounts/{AccountSid}/SIP/IpAccessControlLists/{IpAccessControlListSid}/IpAddresses/{Sid}.json

operationId: `DeleteSipIpAddress`

Delete an IpAddress resource.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The unique id of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this resource. |
| `IpAccessControlListSid` | path | string | yes | The IpAccessControlList Sid that identifies the IpAddress resources to delete. |
| `Sid` | path | string | yes | A 34 character string that uniquely identifies the resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
