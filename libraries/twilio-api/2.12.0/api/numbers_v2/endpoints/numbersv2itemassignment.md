# Twilio - Numbers 1.0.0 — NumbersV2ItemAssignment

## GET /v2/RegulatoryCompliance/Bundles/{BundleSid}/ItemAssignments

operationId: `ListItemAssignment`

Retrieve a list of all Assigned Items for an account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `BundleSid` | path | string | yes | The unique string that we created to identify the Bundle resource. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v2/RegulatoryCompliance/Bundles/{BundleSid}/ItemAssignments

operationId: `CreateItemAssignment`

Create a new Assigned Item.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `BundleSid` | path | string | yes | The unique string that we created to identify the Bundle resource. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `ObjectSid` | string | yes | The SID of an object bag that holds information of the different items. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `numbers.v2.regulatory_compliance.bundle.item_assignment` |

## GET /v2/RegulatoryCompliance/Bundles/{BundleSid}/ItemAssignments/{Sid}

operationId: `FetchItemAssignment`

Fetch specific Assigned Item Instance.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `BundleSid` | path | string | yes | The unique string that we created to identify the Bundle resource. |
| `Sid` | path | string | yes | The unique string that we created to identify the Identity resource. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `numbers.v2.regulatory_compliance.bundle.item_assignment` |

## DELETE /v2/RegulatoryCompliance/Bundles/{BundleSid}/ItemAssignments/{Sid}

operationId: `DeleteItemAssignment`

Remove an Assignment Item Instance.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `BundleSid` | path | string | yes | The unique string that we created to identify the Bundle resource. |
| `Sid` | path | string | yes | The unique string that we created to identify the Identity resource. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
