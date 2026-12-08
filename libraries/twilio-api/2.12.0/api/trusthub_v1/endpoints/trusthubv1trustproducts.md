# Twilio - Trusthub 1.0.0 — TrusthubV1TrustProducts

## GET /v1/TrustProducts

operationId: `ListTrustProduct`

Retrieve a list of all Trust Products for an account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Status` | query | `trust_product_enum_status` |  | The verification status of the Trust Product resource. |
| `FriendlyName` | query | string |  | The string that you assigned to describe the resource. |
| `PolicySid` | query | string |  | The unique string of a policy that is associated to the Trust Product resource. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/TrustProducts

operationId: `CreateTrustProduct`

Create a new Trust Product.

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes | The string that you assigned to describe the resource. |
| `Email` | string | yes | The email address that will receive updates when the Trust Product resource changes status. |
| `PolicySid` | string | yes | The unique string of a policy that is associated to the Trust Product resource. |
| `StatusCallback` | string (uri) |  | The URL we call to inform your application of status changes. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `trusthub.v1.trust_product` |

## GET /v1/TrustProducts/{Sid}

operationId: `FetchTrustProduct`

Fetch a specific Trust Product instance.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The unique string that we created to identify the Trust Product resource. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `trusthub.v1.trust_product` |

## POST /v1/TrustProducts/{Sid}

operationId: `UpdateTrustProduct`

Updates a Trust Product in an account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The unique string that we created to identify the Trust Product resource. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Status` | `trust_product_enum_status` |  |  |
| `StatusCallback` | string (uri) |  | The URL we call to inform your application of status changes. |
| `FriendlyName` | string |  | The string that you assigned to describe the resource. |
| `Email` | string |  | The email address that will receive updates when the Trust Product resource changes status. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `trusthub.v1.trust_product` |

## DELETE /v1/TrustProducts/{Sid}

operationId: `DeleteTrustProduct`

Delete a specific Trust Product.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The unique string that we created to identify the Trust Product resource. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
