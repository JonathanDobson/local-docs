# Twilio - Voice 1.0.0 — VoiceV1IpRecord

## GET /v1/IpRecords

operationId: `ListIpRecord`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/IpRecords

operationId: `CreateIpRecord`

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `IpAddress` | string | yes | An IP address in dotted decimal notation, IPv4 only. |
| `FriendlyName` | string |  | A descriptive string that you create to describe the resource. It is not unique and can be up to 255 characters long. |
| `CidrPrefixLength` | integer |  | An integer representing the length of the [CIDR](https://tools.ietf.org/html/rfc4632) prefix to use with this IP address. By default the entire IP address is used, which for IPv4 is value 32. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `voice.v1.ip_record` |

## GET /v1/IpRecords/{Sid}

operationId: `FetchIpRecord`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the IP Record resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `voice.v1.ip_record` |

## POST /v1/IpRecords/{Sid}

operationId: `UpdateIpRecord`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the IP Record resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | A descriptive string that you create to describe the resource. It is not unique and can be up to 255 characters long. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `voice.v1.ip_record` |

## DELETE /v1/IpRecords/{Sid}

operationId: `DeleteIpRecord`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the IP Record resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
