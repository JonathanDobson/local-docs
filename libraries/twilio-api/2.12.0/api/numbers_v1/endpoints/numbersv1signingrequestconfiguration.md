# Twilio - Numbers 1.0.0 — NumbersV1SigningRequestConfiguration

## GET /v1/SigningRequest/Configuration

operationId: `ListSigningRequestConfiguration`

Synchronous operation to retrieve configurations for the customer.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Country` | query | string |  | The country ISO code to apply this configuration, this is an optional field, Example: US, MX |
| `Product` | query | string |  | The product or service for which is requesting the signature, this is an optional field, Example: Porting, Hosting |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/SigningRequest/Configuration

operationId: `CreateSigningRequestConfiguration`

Synchronous operation to insert or update a configuration for the customer.

Request body (application/json): object

| Response | Description | Body |
|---|---|---|
| 201 | Created | `numbers.v1.signing_request_configuration` |
