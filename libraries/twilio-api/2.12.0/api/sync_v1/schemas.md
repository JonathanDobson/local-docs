# Twilio - Sync 1.0.0 — schemas

## sync.v1.service

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Service resource. |
| `unique_name` | string |  | An application-defined string that uniquely identifies the resource. It can be used in place of the resource's `sid` in the URL to address the resource. It is a read-only property, it cannot be assigned using REST API. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Service resource. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the Service resource. |
| `webhook_url` | string (uri) |  | The URL we call when Sync objects are manipulated. |
| `webhooks_from_rest_enabled` | boolean |  | Whether the Service instance should call `webhook_url` when the REST API is used to update Sync objects. The default is `false`. |
| `reachability_webhooks_enabled` | boolean |  | Whether the service instance calls `webhook_url` when client endpoints connect to Sync. The default is `false`. |
| `acl_enabled` | boolean |  | Whether token identities in the Service must be granted access to Sync objects by using the [Permissions](https://www.twilio.com/docs/sync/api/sync-permissions) resource. It is disabled (false) by default. |
| `reachability_debouncing_enabled` | boolean |  | Whether every `endpoint_disconnected` event should occur after a configurable delay. The default is `false`, where the `endpoint_disconnected` event occurs immediately after disconnection. When `true`, intervening reconnections can prevent the `endpoint_disconnected` event. |
| `reachability_debouncing_window` | integer |  | The reachability event delay in milliseconds if `reachability_debouncing_enabled` = `true`. Must be between 1,000 and 30,000 and defaults to 5,000. This is the number of milliseconds after the last running client disconnects, and a Sync identity is declared offline, before `webhook_url` is called, if all endpoints remain offline. A reconnection from the same identity by any endpoint during this interval prevents the reachability event from occurring. |
| `links` | object (uri-map) |  | The URLs of related resources. |

## sync.v1.service.document

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Document resource. |
| `unique_name` | string |  | An application-defined string that uniquely identifies the resource. It can be used in place of the resource's `sid` in the URL to address the resource and can be up to 320 characters long. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Document resource. |
| `service_sid` | string |  | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) the resource is associated with. |
| `url` | string (uri) |  | The absolute URL of the Document resource. |
| `links` | object (uri-map) |  | The URLs of resources related to the Sync Document. |
| `revision` | string |  | The current revision of the Sync Document, represented as a string. The `revision` property is used with conditional updates to ensure data consistency. |
| `data` | object |  | An arbitrary, schema-less object that the Sync Document stores. Can be up to 16 KiB in length. |
| `date_expires` | string (date-time) |  | The date and time in GMT when the Sync Document expires and will be deleted, specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. If the Sync Document does not expire, this value is `null`. The Document resource might not be deleted immediately after it expires. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `created_by` | string |  | The identity of the Sync Document's creator. If the Sync Document is created from the client SDK, the value matches the Access Token's `identity` field. If the Sync Document was created from the REST API, the value is `system`. |

## sync.v1.service.document.document_permission

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Document Permission resource. |
| `service_sid` | string |  | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) the resource is associated with. |
| `document_sid` | string |  | The SID of the Sync Document to which the Document Permission applies. |
| `identity` | string |  | The application-defined string that uniquely identifies the resource's User within the Service to an FPA token. |
| `read` | boolean |  | Whether the identity can read the Sync Document. |
| `write` | boolean |  | Whether the identity can update the Sync Document. |
| `manage` | boolean |  | Whether the identity can delete the Sync Document. |
| `url` | string (uri) |  | The absolute URL of the Sync Document Permission resource. |

## sync.v1.service.sync_list

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Sync List resource. |
| `unique_name` | string |  | An application-defined string that uniquely identifies the resource. It can be used in place of the resource's `sid` in the URL to address the resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Sync List resource. |
| `service_sid` | string |  | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) the resource is associated with. |
| `url` | string (uri) |  | The absolute URL of the Sync List resource. |
| `links` | object (uri-map) |  | The URLs of the Sync List's nested resources. |
| `revision` | string |  | The current revision of the Sync List, represented as a string. |
| `date_expires` | string (date-time) |  | The date and time in GMT when the Sync List expires and will be deleted, specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. If the Sync List does not expire, this value is `null`. The Sync List might not be deleted immediately after it expires. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `created_by` | string |  | The identity of the Sync List's creator. If the Sync List is created from the client SDK, the value matches the Access Token's `identity` field. If the Sync List was created from the REST API, the value is `system`. |

## sync.v1.service.sync_list.sync_list_item

| Field | Type | Required | Description |
|---|---|---|---|
| `index` | integer |  | The automatically generated index of the List Item. The `index` values of the List Items in a Sync List can have gaps in their sequence. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the List Item resource. |
| `service_sid` | string |  | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) the resource is associated with. |
| `list_sid` | string |  | The SID of the Sync List that contains the List Item. |
| `url` | string (uri) |  | The absolute URL of the List Item resource. |
| `revision` | string |  | The current revision of the item, represented as a string. |
| `data` | object |  | An arbitrary, schema-less object that the List Item stores. Can be up to 16 KiB in length. |
| `date_expires` | string (date-time) |  | The date and time in GMT when the List Item expires and will be deleted, specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. If the List Item does not expire, this value is `null`. The List Item resource might not be deleted immediately after it expires. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `created_by` | string |  | The identity of the List Item's creator. If the item is created from the client SDK, the value matches the Access Token's `identity` field. If the item was created from the REST API, the value is `system`. |

## sync.v1.service.sync_list.sync_list_permission

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Sync List Permission resource. |
| `service_sid` | string |  | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) the resource is associated with. |
| `list_sid` | string |  | The SID of the Sync List to which the Permission applies. |
| `identity` | string |  | The application-defined string that uniquely identifies the resource's User within the Service to an FPA token. |
| `read` | boolean |  | Whether the identity can read the Sync List and its Items. |
| `write` | boolean |  | Whether the identity can create, update, and delete Items in the Sync List. |
| `manage` | boolean |  | Whether the identity can delete the Sync List. |
| `url` | string (uri) |  | The absolute URL of the Sync List Permission resource. |

## sync.v1.service.sync_map

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Sync Map resource. |
| `unique_name` | string |  | An application-defined string that uniquely identifies the resource. It can be used in place of the resource's `sid` in the URL to address the resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Sync Map resource. |
| `service_sid` | string |  | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) the resource is associated with. |
| `url` | string (uri) |  | The absolute URL of the Sync Map resource. |
| `links` | object (uri-map) |  | The URLs of the Sync Map's nested resources. |
| `revision` | string |  | The current revision of the Sync Map, represented as a string. |
| `date_expires` | string (date-time) |  | The date and time in GMT when the Sync Map expires and will be deleted, specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. If the Sync Map does not expire, this value is `null`. The Sync Map might not be deleted immediately after it expires. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `created_by` | string |  | The identity of the Sync Map's creator. If the Sync Map is created from the client SDK, the value matches the Access Token's `identity` field. If the Sync Map was created from the REST API, the value is `system`. |

## sync.v1.service.sync_map.sync_map_item

| Field | Type | Required | Description |
|---|---|---|---|
| `key` | string |  | The unique, user-defined key for the Map Item. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Map Item resource. |
| `service_sid` | string |  | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) the resource is associated with. |
| `map_sid` | string |  | The SID of the Sync Map that contains the Map Item. |
| `url` | string (uri) |  | The absolute URL of the Map Item resource. |
| `revision` | string |  | The current revision of the Map Item, represented as a string. |
| `data` | object |  | An arbitrary, schema-less object that the Map Item stores. Can be up to 16 KiB in length. |
| `date_expires` | string (date-time) |  | The date and time in GMT when the Map Item expires and will be deleted, specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. If the Map Item does not expire, this value is `null`. The Map Item might not be deleted immediately after it expires. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `created_by` | string |  | The identity of the Map Item's creator. If the Map Item is created from the client SDK, the value matches the Access Token's `identity` field. If the Map Item was created from the REST API, the value is `system`. |

## sync.v1.service.sync_map.sync_map_permission

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Sync Map Permission resource. |
| `service_sid` | string |  | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) the resource is associated with. |
| `map_sid` | string |  | The SID of the Sync Map to which the Permission applies. |
| `identity` | string |  | The application-defined string that uniquely identifies the resource's User within the Service to an FPA token. |
| `read` | boolean |  | Whether the identity can read the Sync Map and its Items. |
| `write` | boolean |  | Whether the identity can create, update, and delete Items in the Sync Map. |
| `manage` | boolean |  | Whether the identity can delete the Sync Map. |
| `url` | string (uri) |  | The absolute URL of the Sync Map Permission resource. |

## sync.v1.service.sync_stream

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Sync Stream resource. |
| `unique_name` | string |  | An application-defined string that uniquely identifies the resource. It can be used in place of the resource's `sid` in the URL to address the resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Sync Stream resource. |
| `service_sid` | string |  | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) the resource is associated with. |
| `url` | string (uri) |  | The absolute URL of the Message Stream resource. |
| `links` | object (uri-map) |  | The URLs of the Stream's nested resources. |
| `date_expires` | string (date-time) |  | The date and time in GMT when the Message Stream expires and will be deleted, specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. If the Message Stream does not expire, this value is `null`. The Stream might not be deleted immediately after it expires. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `created_by` | string |  | The identity of the Stream's creator. If the Stream is created from the client SDK, the value matches the Access Token's `identity` field. If the Stream was created from the REST API, the value is 'system'. |

## sync.v1.service.sync_stream.stream_message

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Stream Message resource. |
| `data` | object |  | An arbitrary, schema-less object that contains the Stream Message body. Can be up to 4 KiB in length. |

## sync_list_item_enum_query_from_bound_type

Type: string enum: inclusive, exclusive

## sync_list_item_enum_query_result_order

Type: string enum: asc, desc

## sync_map_item_enum_query_from_bound_type

Type: string enum: inclusive, exclusive

## sync_map_item_enum_query_result_order

Type: string enum: asc, desc

