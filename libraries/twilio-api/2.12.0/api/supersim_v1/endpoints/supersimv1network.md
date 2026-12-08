# Twilio - Supersim 1.0.0 — SupersimV1Network

## GET /v1/Networks/{Sid}

operationId: `FetchNetwork`

Fetch a Network resource.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Network resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `supersim.v1.network` |

## GET /v1/Networks

operationId: `ListNetwork`

Retrieve a list of Network resources.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `IsoCountry` | query | string |  | The [ISO country code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) of the Network resources to read. |
| `Mcc` | query | string |  | The 'mobile country code' of a country. Network resources with this `mcc` in their `identifiers` will be read. |
| `Mnc` | query | string |  | The 'mobile network code' of a mobile operator network. Network resources with this `mnc` in their `identifiers` will be read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
