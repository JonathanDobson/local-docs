# Twilio - Numbers 1.0.0 — NumbersV2SupportingDocumentType

## GET /v2/RegulatoryCompliance/SupportingDocumentTypes

operationId: `ListSupportingDocumentType`

Retrieve a list of all Supporting Document Types.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## GET /v2/RegulatoryCompliance/SupportingDocumentTypes/{Sid}

operationId: `FetchSupportingDocumentType`

Fetch a specific Supporting Document Type Instance.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The unique string that identifies the Supporting Document Type resource. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `numbers.v2.regulatory_compliance.supporting_document_type` |
