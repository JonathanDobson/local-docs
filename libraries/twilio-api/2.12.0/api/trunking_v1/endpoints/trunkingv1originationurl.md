# Twilio - Trunking 1.0.0 — TrunkingV1OriginationUrl

## GET /v1/Trunks/{TrunkSid}/OriginationUrls/{Sid}

operationId: `FetchOriginationUrl`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `TrunkSid` | path | string | yes | The SID of the Trunk from which to fetch the OriginationUrl. |
| `Sid` | path | string | yes | The unique string that we created to identify the OriginationUrl resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `trunking.v1.trunk.origination_url` |

## POST /v1/Trunks/{TrunkSid}/OriginationUrls/{Sid}

operationId: `UpdateOriginationUrl`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `TrunkSid` | path | string | yes | The SID of the Trunk from which to update the OriginationUrl. |
| `Sid` | path | string | yes | The unique string that we created to identify the OriginationUrl resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Weight` | integer |  | The value that determines the relative share of the load the URI should receive compared to other URIs with the same priority. Can be an integer from 1 to 65535, inclusive, and the default is 10. URLs with higher values receive more load than those with lower ones with the same priority. |
| `Priority` | integer |  | The relative importance of the URI. Can be an integer from 0 to 65535, inclusive, and the default is 10. The lowest number represents the most important URI. |
| `Enabled` | boolean |  | Whether the URL is enabled. The default is `true`. |
| `FriendlyName` | string |  | A descriptive string that you create to describe the resource. It can be up to 64 characters long. |
| `SipUrl` | string (uri) |  | The SIP address you want Twilio to route your Origination calls to. This must be a `sip:` schema. `sips` is NOT supported. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `trunking.v1.trunk.origination_url` |

## DELETE /v1/Trunks/{TrunkSid}/OriginationUrls/{Sid}

operationId: `DeleteOriginationUrl`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `TrunkSid` | path | string | yes | The SID of the Trunk from which to delete the OriginationUrl. |
| `Sid` | path | string | yes | The unique string that we created to identify the OriginationUrl resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Trunks/{TrunkSid}/OriginationUrls

operationId: `ListOriginationUrl`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `TrunkSid` | path | string | yes | The SID of the Trunk from which to read the OriginationUrl. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Trunks/{TrunkSid}/OriginationUrls

operationId: `CreateOriginationUrl`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `TrunkSid` | path | string | yes | The SID of the Trunk to associate the resource with. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Weight` | integer | yes | The value that determines the relative share of the load the URI should receive compared to other URIs with the same priority. Can be an integer from 1 to 65535, inclusive, and the default is 10. URLs with higher values receive more load than those with lower ones with the same priority. |
| `Priority` | integer | yes | The relative importance of the URI. Can be an integer from 0 to 65535, inclusive, and the default is 10. The lowest number represents the most important URI. |
| `Enabled` | boolean | yes | Whether the URL is enabled. The default is `true`. |
| `FriendlyName` | string | yes | A descriptive string that you create to describe the resource. It can be up to 64 characters long. |
| `SipUrl` | string (uri) | yes | The SIP address you want Twilio to route your Origination calls to. This must be a `sip:` schema. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `trunking.v1.trunk.origination_url` |
