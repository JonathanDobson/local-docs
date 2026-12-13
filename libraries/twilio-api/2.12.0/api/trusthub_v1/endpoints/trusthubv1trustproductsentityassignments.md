# Twilio - Trusthub 1.0.0 — TrusthubV1TrustProductsEntityAssignments

## GET /v1/TrustProducts/{TrustProductSid}/EntityAssignments

operationId: `ListTrustProductEntityAssignment`

Retrieve a list of all Assigned Items for an account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `TrustProductSid` | path | string | yes | The unique string that we created to identify the TrustProduct resource. |
| `ObjectType` | query | string |  | A string to filter the results by (EndUserType or SupportingDocumentType) machine-name. This is useful when you want to retrieve the entity-assignment of a specific end-user or supporting document. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/TrustProducts/{TrustProductSid}/EntityAssignments

operationId: `CreateTrustProductEntityAssignment`

Create a new Assigned Item.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `TrustProductSid` | path | string | yes | The unique string that we created to identify the TrustProduct resource. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `ObjectSid` | string | yes | The SID of an object bag that holds information of the different items. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `trusthub.v1.trust_product.trust_product_entity_assignment` |

## GET /v1/TrustProducts/{TrustProductSid}/EntityAssignments/{Sid}

operationId: `FetchTrustProductEntityAssignment`

Fetch specific Assigned Item Instance.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `TrustProductSid` | path | string | yes | The unique string that we created to identify the TrustProduct resource. |
| `Sid` | path | string | yes | The unique string that we created to identify the Identity resource. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `trusthub.v1.trust_product.trust_product_entity_assignment` |

## DELETE /v1/TrustProducts/{TrustProductSid}/EntityAssignments/{Sid}

operationId: `DeleteTrustProductEntityAssignment`

Remove an Assignment Item Instance.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `TrustProductSid` | path | string | yes | The unique string that we created to identify the TrustProduct resource. |
| `Sid` | path | string | yes | The unique string that we created to identify the Identity resource. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
