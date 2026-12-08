# Twilio - Knowledge 1.0.0 — schemas

## knowledge.v1.service.create_knowledge_request

| Field | Type | Required | Description |
|---|---|---|---|
| `description` | string |  | The description of the knowledge source. |
| `knowledge_source_details` | object |  | The details of the knowledge source based on the type. |
| `name` | string | yes | The name of the tool. |
| `policy` | `knowledge.v1.service.create_policy_request` |  | The policy associated with the knowledge source. |
| `type` | string | yes | The type of the knowledge source. |
| `embedding_model` | string |  | The embedding model to be used for the knowledge source. It's required for 'Database' type but disallowed for other types. |

## knowledge.v1.service.create_policy_request

| Field | Type | Required | Description |
|---|---|---|---|
| `description` | string |  | The description of the policy. |
| `id` | string |  | The Policy ID. |
| `name` | string |  | The name of the policy. |
| `policy_details` |  | yes |  |
| `type` | string |  | The description of the policy. |

## knowledge.v1.service.create_tag_request

| Field | Type | Required | Description |
|---|---|---|---|
| `key` | string | yes | The key of the tag. |
| `twilio_tag` | boolean |  | Whether the tag is a Twilio tag. |
| `allows_multiple` | boolean | yes | Whether the tag allows multiple values. |

## knowledge.v1.service.create_tag_value_request

| Field | Type | Required | Description |
|---|---|---|---|
| `value` | string | yes | The value of the tag. |
| `enabled` | boolean | yes | Whether the tag value is enabled. |
| `tag_id` | string | yes | The ID of the tag. |

## knowledge.v1.service.knowledge

| Field | Type | Required | Description |
|---|---|---|---|
| `description` | string |  | The type of knowledge source. |
| `id` | string | yes | The description of knowledge. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Knowledge resource. |
| `knowledge_source_details` | object |  | The details of the knowledge source based on the type. |
| `name` | string | yes | The name of the knowledge source. |
| `status` | string |  | The status of processing the knowledge source ('QUEUED', 'PROCESSING', 'COMPLETED', 'FAILED') |
| `type` | string | yes | The type of knowledge source ('Web', 'Database', 'Text', 'File') |
| `url` | string |  | The url of the knowledge resource. |
| `embedding_model` | string |  | The embedding model to be used for the knowledge source. |
| `date_created` | string (date-time) | yes | The date and time in GMT when the Knowledge was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) | yes | The date and time in GMT when the Knowledge was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |

## knowledge.v1.service.knowledge_chunk

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Knowledge resource. |
| `content` | string |  | The chunk content. |
| `metadata` | object |  | The metadata of the chunk. |
| `date_created` | string (date-time) |  | The date and time in GMT when the Chunk was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the Chunk was updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |

## knowledge.v1.service.knowledge_chunk_with_score

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Knowledge resource. |
| `content` | string |  | The chunk content. |
| `metadata` | object |  | The metadata of the chunk. |
| `date_created` | string (date-time) |  | The date and time in GMT when the Chunk was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the Chunk was updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `score` | number (float) |  | The score associated with the chunk. |
| `knowledge_id` | string |  | The knowledge ID associated with the chunk. |

## knowledge.v1.service.knowledge_status

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Knowledge resource. |
| `status` | string | yes | The status of processing the knowledge source ('QUEUED', 'PROCESSING', 'COMPLETED', 'FAILED') |
| `last_status` | string |  | The last status of processing the knowledge source ('QUEUED', 'PROCESSING', 'COMPLETED', 'FAILED') |
| `date_updated` | string (date-time) |  | The date and time in GMT when the Knowledge was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |

## knowledge.v1.service.tag

| Field | Type | Required | Description |
|---|---|---|---|
| `key` | string | yes | The key of the tag. |
| `id` | string | yes | The ID of the tag. |
| `date_created` | string (date-time) | yes | The date and time in GMT when the Tag was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) | yes | The date and time in GMT when the Tag was updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `allows_multiple` | boolean | yes | Whether the tag allows multiple values. |
| `twilio_tag` | boolean |  | Whether the tag is a Twilio tag. |
| `account_sid` | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Tag resource. |
| `url` | string | yes | The URL of the Tag resource. |

## knowledge.v1.service.tag_value

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | The ID of the tag value. |
| `value` | string | yes | The value of the tag. |
| `enabled` | boolean | yes | Whether the tag value is enabled. |
| `tag_id` | string | yes | The ID of the tag. |
| `date_created` | string (date-time) | yes | The date and time in GMT when the Tag Value was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) | yes | The date and time in GMT when the Tag Value was updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string | yes | The URL of the Tag Value resource. |
| `resource_id` | string | yes | The ID of the resource. |
| `resource_type` | string | yes | The type of the resource. |
| `account_sid` | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Tag Value resource. |

## knowledge.v1.service.update_knowledge_request

| Field | Type | Required | Description |
|---|---|---|---|
| `description` | string |  | The description of the knowledge source. |
| `knowledge_source_details` | object |  | The details of the knowledge source based on the type. |
| `name` | string |  | The name of the knowledge source. |
| `policy` | `knowledge.v1.service.create_policy_request` |  | The policy associated with the knowledge source. |
| `type` | string |  | The description of the knowledge source. |
| `embedding_model` | string |  | The embedding model to be used for the knowledge source. It's only applicable to 'Database' type. |

## knowledge.v1.service.update_tag_request

| Field | Type | Required | Description |
|---|---|---|---|
| `key` | string |  | The key of the tag. |
| `allows_multiple` | boolean |  | Whether the tag allows multiple values. |

## knowledge.v1.service.update_tag_value_request

| Field | Type | Required | Description |
|---|---|---|---|
| `value` | string |  | The value of the tag. |
| `enabled` | boolean |  | Whether the tag value is enabled. |

## tags

Array of tag and value pairs for tag filtering.

Type: array of object

