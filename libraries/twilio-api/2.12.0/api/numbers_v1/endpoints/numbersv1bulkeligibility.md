# Twilio - Numbers 1.0.0 — NumbersV1BulkEligibility

## POST /v1/HostedNumber/Eligibility/Bulk

operationId: `CreateBulkEligibility`

Create a bulk eligibility check for a set of numbers that you want to host in Twilio.

Request body (application/json): object

| Response | Description | Body |
|---|---|---|
| 202 | Accepted | `numbers.v1.bulk_eligibility` |

## GET /v1/HostedNumber/Eligibility/Bulk/{RequestId}

operationId: `FetchBulkEligibility`

Fetch an eligibility bulk check that you requested to host in Twilio.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `RequestId` | path | string | yes | The SID of the bulk eligibility check that you want to know about. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `numbers.v1.bulk_eligibility` |
