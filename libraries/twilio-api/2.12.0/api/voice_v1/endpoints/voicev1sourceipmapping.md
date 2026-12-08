# Twilio - Voice 1.0.0 — VoiceV1SourceIpMapping

## GET /v1/SourceIpMappings

operationId: `ListSourceIpMapping`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/SourceIpMappings

operationId: `CreateSourceIpMapping`

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `IpRecordSid` | string | yes | The Twilio-provided string that uniquely identifies the IP Record resource to map from. |
| `SipDomainSid` | string | yes | The SID of the SIP Domain that the IP Record should be mapped to. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `voice.v1.source_ip_mapping` |

## GET /v1/SourceIpMappings/{Sid}

operationId: `FetchSourceIpMapping`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the IP Record resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `voice.v1.source_ip_mapping` |

## POST /v1/SourceIpMappings/{Sid}

operationId: `UpdateSourceIpMapping`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the IP Record resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `SipDomainSid` | string | yes | The SID of the SIP Domain that the IP Record should be mapped to. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `voice.v1.source_ip_mapping` |

## DELETE /v1/SourceIpMappings/{Sid}

operationId: `DeleteSourceIpMapping`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the IP Record resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
