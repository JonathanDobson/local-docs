# Twilio - Numbers 1.0.0 — NumbersV2BundleCopy

## GET /v2/RegulatoryCompliance/Bundles/{BundleSid}/Copies

operationId: `ListBundleCopy`

Retrieve a list of all Bundles Copies for a Bundle.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `BundleSid` | path | string | yes | The unique string that we created to identify the Bundle resource. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v2/RegulatoryCompliance/Bundles/{BundleSid}/Copies

operationId: `CreateBundleCopy`

Creates a new copy of a Bundle. It will internally create copies of all the bundle items (identities and documents) of the original bundle

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `BundleSid` | path | string | yes | The unique string that identifies the Bundle to be copied. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | The string that you assigned to describe the copied bundle. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `numbers.v2.regulatory_compliance.bundle.bundle_copy` |
