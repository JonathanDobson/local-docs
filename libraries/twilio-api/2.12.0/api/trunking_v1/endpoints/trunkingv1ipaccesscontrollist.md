# Twilio - Trunking 1.0.0 — TrunkingV1IpAccessControlList

## GET /v1/Trunks/{TrunkSid}/IpAccessControlLists/{Sid}

operationId: `FetchIpAccessControlList`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `TrunkSid` | path | string | yes | The SID of the Trunk from which to fetch the IP Access Control List. |
| `Sid` | path | string | yes | The unique string that we created to identify the IpAccessControlList resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `trunking.v1.trunk.ip_access_control_list` |

## DELETE /v1/Trunks/{TrunkSid}/IpAccessControlLists/{Sid}

operationId: `DeleteIpAccessControlList`

Remove an associated IP Access Control List from a Trunk

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `TrunkSid` | path | string | yes | The SID of the Trunk from which to delete the IP Access Control List. |
| `Sid` | path | string | yes | The unique string that we created to identify the IpAccessControlList resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Trunks/{TrunkSid}/IpAccessControlLists

operationId: `ListIpAccessControlList`

List all IP Access Control Lists for a Trunk

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `TrunkSid` | path | string | yes | The SID of the Trunk from which to read the IP Access Control Lists. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Trunks/{TrunkSid}/IpAccessControlLists

operationId: `CreateIpAccessControlList`

Associate an IP Access Control List with a Trunk

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `TrunkSid` | path | string | yes | The SID of the Trunk to associate the IP Access Control List with. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `IpAccessControlListSid` | string | yes | The SID of the [IP Access Control List](https://www.twilio.com/docs/voice/sip/api/sip-ipaccesscontrollist-resource) that you want to associate with the trunk. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `trunking.v1.trunk.ip_access_control_list` |
