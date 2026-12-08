# Twilio - Supersim 1.0.0 — SupersimV1NetworkAccessProfile

## GET /v1/NetworkAccessProfiles

operationId: `ListNetworkAccessProfile`

Retrieve a list of Network Access Profiles from your account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/NetworkAccessProfiles

operationId: `CreateNetworkAccessProfile`

Create a new Network Access Profile

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `UniqueName` | string |  | An application-defined string that uniquely identifies the resource. It can be used in place of the resource's `sid` in the URL to address the resource. |
| `Networks` | array of string |  | List of Network SIDs that this Network Access Profile will allow connections to. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `supersim.v1.network_access_profile` |

## GET /v1/NetworkAccessProfiles/{Sid}

operationId: `FetchNetworkAccessProfile`

Fetch a Network Access Profile instance from your account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Network Access Profile resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `supersim.v1.network_access_profile` |

## POST /v1/NetworkAccessProfiles/{Sid}

operationId: `UpdateNetworkAccessProfile`

Updates the given properties of a Network Access Profile in your account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Network Access Profile to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `UniqueName` | string |  | The new unique name of the Network Access Profile. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `supersim.v1.network_access_profile` |
