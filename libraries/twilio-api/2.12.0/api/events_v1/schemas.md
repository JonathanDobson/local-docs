# Twilio - Events 1.0.0 — schemas

## events.v1.event_type

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string |  | A string that uniquely identifies this Event Type. |
| `schema_id` | string |  | A string that uniquely identifies the Schema this Event Type adheres to. |
| `date_created` | string (date-time) |  | The date that this Event Type was created, given in ISO 8601 format. |
| `date_updated` | string (date-time) |  | The date that this Event Type was updated, given in ISO 8601 format. |
| `description` | string |  | A human readable description for this Event Type. |
| `status` | string |  | A string that describes how this Event Type can be used. For example: `available`, `deprecated`, `restricted`, `discontinued`. When the status is `available`, the Event Type can be used normally. |
| `documentation_url` | string |  | The URL to the documentation or to the most relevant Twilio Changelog entry of this Event Type. |
| `url` | string (uri) |  | The URL of this resource. |
| `links` | object (uri-map) |  |  |

## events.v1.schema

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string |  | The unique identifier of the schema. Each schema can have multiple versions, that share the same id. |
| `url` | string (uri) |  | The URL of this resource. |
| `links` | object (uri-map) |  | Contains a dictionary of URL links to nested resources of this schema. |
| `latest_version_date_created` | string (date-time) |  | The date that the latest schema version was created, given in ISO 8601 format. |
| `latest_version` | integer |  | The latest version published of this schema. |

## events.v1.schema.schema_version

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string |  | The unique identifier of the schema. Each schema can have multiple versions, that share the same id. |
| `schema_version` | integer |  | The version of this schema. |
| `date_created` | string (date-time) |  | The date the schema version was created, given in ISO 8601 format. |
| `url` | string (uri) |  | The URL of this resource. |
| `raw` | string (uri) |  |  |

## events.v1.sink

| Field | Type | Required | Description |
|---|---|---|---|
| `date_created` | string (date-time) |  | The date that this Sink was created, given in ISO 8601 format. |
| `date_updated` | string (date-time) |  | The date that this Sink was updated, given in ISO 8601 format. |
| `description` | string |  | A human readable description for the Sink |
| `sid` | string |  | A 34 character string that uniquely identifies this Sink. |
| `sink_configuration` | object |  | The information required for Twilio to connect to the provided Sink encoded as JSON. |
| `sink_type` | `sink_enum_sink_type` |  |  |
| `status` | `sink_enum_status` |  |  |
| `url` | string (uri) |  | The URL of this resource. |
| `links` | object (uri-map) |  | Contains a dictionary of URL links to nested resources of this Sink. |

## events.v1.sink.sink_test

| Field | Type | Required | Description |
|---|---|---|---|
| `result` | string |  | Feedback indicating whether the test event was generated. |

## events.v1.sink.sink_validate

| Field | Type | Required | Description |
|---|---|---|---|
| `result` | string |  | Feedback indicating whether the given Sink was validated. |

## events.v1.subscription

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique SID identifier of the Account. |
| `sid` | string |  | A 34 character string that uniquely identifies this Subscription. |
| `date_created` | string (date-time) |  | The date that this Subscription was created, given in ISO 8601 format. |
| `date_updated` | string (date-time) |  | The date that this Subscription was updated, given in ISO 8601 format. |
| `description` | string |  | A human readable description for the Subscription |
| `sink_sid` | string |  | The SID of the sink that events selected by this subscription should be sent to. Sink must be active for the subscription to be created. |
| `url` | string (uri) |  | The URL of this resource. |
| `links` | object (uri-map) |  | Contains a dictionary of URL links to nested resources of this Subscription. |

## events.v1.subscription.subscribed_event

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique SID identifier of the Account. |
| `type` | string |  | Type of event being subscribed to. |
| `schema_version` | integer |  | The schema version that the Subscription should use. |
| `subscription_sid` | string |  | The unique SID identifier of the Subscription. |
| `url` | string (uri) |  | The URL of this resource. |

## sink_enum_sink_type

The Sink type. Can only be "kinesis" or "webhook" currently.

Type: string enum: kinesis, webhook, segment, email

## sink_enum_status

The Status of this Sink. One of `initialized`, `validating`, `active` or `failed`.

Type: string enum: initialized, validating, active, failed

