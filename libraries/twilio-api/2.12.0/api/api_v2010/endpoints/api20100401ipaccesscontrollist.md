# Twilio - Api 1.0.0 — Api20100401IpAccessControlList

## GET /2010-04-01/Accounts/{AccountSid}/SIP/IpAccessControlLists.json

operationId: `ListSipIpAccessControlList`

Retrieve a list of IpAccessControlLists that belong to the account used to make the request

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The unique id of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this resource. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /2010-04-01/Accounts/{AccountSid}/SIP/IpAccessControlLists.json

operationId: `CreateSipIpAccessControlList`

Create a new IpAccessControlList resource

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The unique id of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this resource. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes | A human readable descriptive text that describes the IpAccessControlList, up to 255 characters long. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `api.v2010.account.sip.sip_ip_access_control_list` |

## GET /2010-04-01/Accounts/{AccountSid}/SIP/IpAccessControlLists/{Sid}.json

operationId: `FetchSipIpAccessControlList`

Fetch a specific instance of an IpAccessControlList

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The unique id of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this resource. |
| `Sid` | path | string | yes | A 34 character string that uniquely identifies the resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.sip.sip_ip_access_control_list` |

## POST /2010-04-01/Accounts/{AccountSid}/SIP/IpAccessControlLists/{Sid}.json

operationId: `UpdateSipIpAccessControlList`

Rename an IpAccessControlList

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The unique id of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this resource. |
| `Sid` | path | string | yes | A 34 character string that uniquely identifies the resource to udpate. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes | A human readable descriptive text, up to 255 characters long. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.sip.sip_ip_access_control_list` |

## DELETE /2010-04-01/Accounts/{AccountSid}/SIP/IpAccessControlLists/{Sid}.json

operationId: `DeleteSipIpAccessControlList`

Delete an IpAccessControlList from the requested account

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The unique id of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this resource. |
| `Sid` | path | string | yes | A 34 character string that uniquely identifies the resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
