# Twilio - Numbers 1.0.0 — NumbersV2BulkHostedNumberOrder

## GET /v2/HostedNumber/Orders/Bulk/{BulkHostingSid}

operationId: `FetchBulkHostedNumberOrder`

Fetch a specific BulkHostedNumberOrder.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `BulkHostingSid` | path | string | yes | A 34 character string that uniquely identifies this BulkHostedNumberOrder. |
| `OrderStatus` | query | string |  | Order status can be used for filtering on Hosted Number Order status values. To see a complete list of order statuses, please check 'https://www.twilio.com/docs/phone-numbers/hosted-numbers/hosted-numbers-api/hosted-number-order-resource#status-values'. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `numbers.v2.bulk_hosted_number_order` |

## POST /v2/HostedNumber/Orders/Bulk

operationId: `CreateBulkHostedNumberOrder`

Host multiple phone numbers on Twilio's platform.

Request body (application/json): object

| Response | Description | Body |
|---|---|---|
| 202 | Accepted | `numbers.v2.bulk_hosted_number_order` |
