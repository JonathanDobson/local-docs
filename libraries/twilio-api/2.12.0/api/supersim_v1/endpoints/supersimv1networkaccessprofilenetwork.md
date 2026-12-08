# Twilio - Supersim 1.0.0 — SupersimV1NetworkAccessProfileNetwork

## GET /v1/NetworkAccessProfiles/{NetworkAccessProfileSid}/Networks

operationId: `ListNetworkAccessProfileNetwork`

Retrieve a list of Network Access Profile resource's Network resource.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `NetworkAccessProfileSid` | path | string | yes | The unique string that identifies the Network Access Profile resource. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/NetworkAccessProfiles/{NetworkAccessProfileSid}/Networks

operationId: `CreateNetworkAccessProfileNetwork`

Add a Network resource to the Network Access Profile resource.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `NetworkAccessProfileSid` | path | string | yes | The unique string that identifies the Network Access Profile resource. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Network` | string | yes | The SID of the Network resource to be added to the Network Access Profile resource. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `supersim.v1.network_access_profile.network_access_profile_network` |

## GET /v1/NetworkAccessProfiles/{NetworkAccessProfileSid}/Networks/{Sid}

operationId: `FetchNetworkAccessProfileNetwork`

Fetch a Network Access Profile resource's Network resource.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `NetworkAccessProfileSid` | path | string | yes | The unique string that identifies the Network Access Profile resource. |
| `Sid` | path | string | yes | The SID of the Network resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `supersim.v1.network_access_profile.network_access_profile_network` |

## DELETE /v1/NetworkAccessProfiles/{NetworkAccessProfileSid}/Networks/{Sid}

operationId: `DeleteNetworkAccessProfileNetwork`

Remove a Network resource from the Network Access Profile resource's.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `NetworkAccessProfileSid` | path | string | yes | The unique string that identifies the Network Access Profile resource. |
| `Sid` | path | string | yes | The SID of the Network resource to be removed from the Network Access Profile resource. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
