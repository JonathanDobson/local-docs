# Twilio - Numbers 1.0.0 — NumbersV2SupportingDocument

## GET /v2/RegulatoryCompliance/SupportingDocuments

operationId: `ListSupportingDocument`

Retrieve a list of all Supporting Document for an account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v2/RegulatoryCompliance/SupportingDocuments

operationId: `CreateSupportingDocument`

Create a new Supporting Document.

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes | The string that you assigned to describe the resource. |
| `Type` | string | yes | The type of the Supporting Document. |
| `Attributes` | object |  | The set of parameters that are the attributes of the Supporting Documents resource which are derived Supporting Document Types. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `numbers.v2.regulatory_compliance.supporting_document` |

## GET /v2/RegulatoryCompliance/SupportingDocuments/{Sid}

operationId: `FetchSupportingDocument`

Fetch specific Supporting Document Instance.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The unique string created by Twilio to identify the Supporting Document resource. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `numbers.v2.regulatory_compliance.supporting_document` |

## POST /v2/RegulatoryCompliance/SupportingDocuments/{Sid}

operationId: `UpdateSupportingDocument`

Update an existing Supporting Document.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The unique string created by Twilio to identify the Supporting Document resource. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | The string that you assigned to describe the resource. |
| `Attributes` | object |  | The set of parameters that are the attributes of the Supporting Document resource which are derived Supporting Document Types. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `numbers.v2.regulatory_compliance.supporting_document` |

## DELETE /v2/RegulatoryCompliance/SupportingDocuments/{Sid}

operationId: `DeleteSupportingDocument`

Delete a specific Supporting Document.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The unique string created by Twilio to identify the Supporting Document resource. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
