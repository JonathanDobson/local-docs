# Twilio - Events 1.0.0 — EventsV1SubscribedEvent

## GET /v1/Subscriptions/{SubscriptionSid}/SubscribedEvents

operationId: `ListSubscribedEvent`

Retrieve a list of all Subscribed Event types for a Subscription.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `SubscriptionSid` | path | string | yes | The unique SID identifier of the Subscription. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Subscriptions/{SubscriptionSid}/SubscribedEvents

operationId: `CreateSubscribedEvent`

Add an event type to a Subscription.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `SubscriptionSid` | path | string | yes | The unique SID identifier of the Subscription. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Type` | string | yes | Type of event being subscribed to. |
| `SchemaVersion` | integer |  | The schema version that the Subscription should use. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `events.v1.subscription.subscribed_event` |
| 200 | OK | `events.v1.subscription.subscribed_event` |

## GET /v1/Subscriptions/{SubscriptionSid}/SubscribedEvents/{Type}

operationId: `FetchSubscribedEvent`

Read an Event for a Subscription.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `SubscriptionSid` | path | string | yes | The unique SID identifier of the Subscription. |
| `Type` | path | string | yes | Type of event being subscribed to. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `events.v1.subscription.subscribed_event` |

## POST /v1/Subscriptions/{SubscriptionSid}/SubscribedEvents/{Type}

operationId: `UpdateSubscribedEvent`

Update an Event for a Subscription.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `SubscriptionSid` | path | string | yes | The unique SID identifier of the Subscription. |
| `Type` | path | string | yes | Type of event being subscribed to. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `SchemaVersion` | integer |  | The schema version that the Subscription should use. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `events.v1.subscription.subscribed_event` |

## DELETE /v1/Subscriptions/{SubscriptionSid}/SubscribedEvents/{Type}

operationId: `DeleteSubscribedEvent`

Remove an event type from a Subscription.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `SubscriptionSid` | path | string | yes | The unique SID identifier of the Subscription. |
| `Type` | path | string | yes | Type of event being subscribed to. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
