# Twilio - Messaging 1.0.0 — MessagingV1Deactivations

## GET /v1/Deactivations

operationId: `FetchDeactivation`

Fetch a list of all United States numbers that have been deactivated on a specific date.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Date` | query | string (date) |  | The request will return a list of all United States Phone Numbers that were deactivated on the day specified by this parameter. This date should be specified in YYYY-MM-DD format. |

| Response | Description | Body |
|---|---|---|
| 307 | Temporary Redirect | `messaging.v1.deactivation` |
