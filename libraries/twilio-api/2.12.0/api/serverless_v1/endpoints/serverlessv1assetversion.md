# Twilio - Serverless 1.0.0 — ServerlessV1AssetVersion

## GET /v1/Services/{ServiceSid}/Assets/{AssetSid}/Versions

operationId: `ListAssetVersion`

Retrieve a list of all Asset Versions.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the Service to read the Asset Version resource from. |
| `AssetSid` | path | string | yes | The SID of the Asset resource that is the parent of the Asset Version resources to read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## GET /v1/Services/{ServiceSid}/Assets/{AssetSid}/Versions/{Sid}

operationId: `FetchAssetVersion`

Retrieve a specific Asset Version.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the Service to fetch the Asset Version resource from. |
| `AssetSid` | path | string | yes | The SID of the Asset resource that is the parent of the Asset Version resource to fetch. |
| `Sid` | path | string | yes | The SID of the Asset Version resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `serverless.v1.service.asset.asset_version` |
