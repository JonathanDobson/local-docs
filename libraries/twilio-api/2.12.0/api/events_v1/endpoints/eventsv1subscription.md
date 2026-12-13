# Twilio - Events 1.0.0 — EventsV1Subscription

## GET /v1/Subscriptions

operationId: `ListSubscription`

Retrieve a paginated list of Subscriptions belonging to the account used to make the request.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `SinkSid` | query | string |  | The SID of the sink that the list of Subscriptions should be filtered by. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Subscriptions

operationId: `CreateSubscription`

Create a new Subscription.

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Description` | string | yes | A human readable description for the Subscription **This value should not contain PII.** |
| `SinkSid` | string | yes | The SID of the sink that events selected by this subscription should be sent to. Sink must be active for the subscription to be created. |
| `Types` | array of | yes | An array of objects containing the subscribed Event Types |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `events.v1.subscription` |

## GET /v1/Subscriptions/{Sid}

operationId: `FetchSubscription`

Fetch a specific Subscription.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this Subscription. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `events.v1.subscription` |

## POST /v1/Subscriptions/{Sid}

operationId: `UpdateSubscription`

Update a Subscription.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this Subscription. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Description` | string |  | A human readable description for the Subscription. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `events.v1.subscription` |

## DELETE /v1/Subscriptions/{Sid}

operationId: `DeleteSubscription`

Delete a specific Subscription.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this Subscription. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
