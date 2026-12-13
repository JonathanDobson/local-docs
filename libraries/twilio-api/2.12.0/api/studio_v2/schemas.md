# Twilio - Studio 1.0.0 — schemas

## execution_enum_status

The status of the Execution. Can be: `active` or `ended`.

Type: string enum: active, ended

## flow_enum_status

The status of the Flow. Can be: `draft` or `published`.

Type: string enum: draft, published

## flow_revision_enum_status

The status of the Flow. Can be: `draft` or `published`.

Type: string enum: draft, published

## flow_validate_enum_status

The status of the Flow. Can be: `draft` or `published`.

Type: string enum: draft, published

## studio.v2.flow

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Flow resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Flow resource. |
| `author_sid` | string |  | The SID of the User that created or last updated the Flow. |
| `friendly_name` | string |  | The string that you assigned to describe the Flow. |
| `definition` | object |  | JSON representation of flow definition. |
| `status` | `flow_enum_status` |  |  |
| `revision` | integer |  | The latest revision number of the Flow's definition. |
| `commit_message` | string |  | Description of change made in the revision. |
| `valid` | boolean |  | Boolean if the flow definition is valid. |
| `errors` | array of |  | List of error in the flow definition. |
| `warnings` | array of |  | List of warnings in the flow definition. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `webhook_url` | string (uri) |  |  |
| `url` | string (uri) |  | The absolute URL of the resource. |
| `links` | object (uri-map) |  | The URLs of the Flow's nested resources. |

## studio.v2.flow.execution

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Execution resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Execution resource. |
| `flow_sid` | string |  | The SID of the Flow. |
| `contact_channel_address` | string |  | The phone number, SIP address or Client identifier that triggered the Execution. Phone numbers are in E.164 format (e.g. +16175551212). SIP addresses are formatted as `name@company.com`. Client identifiers are formatted `client:name`. |
| `contact_sid` | string |  | The SID of the Contact. |
| `flow_version` | integer |  | The Flow version number at the time of Execution creation. |
| `context` | object |  | The current state of the Flow's Execution. As a flow executes, we save its state in this context. We save data that your widgets can access as variables in configuration fields or in text areas as variable substitution. |
| `status` | `execution_enum_status` |  |  |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `initiated_by` | string |  | The SID or identifier that triggered this Execution. For example, a Call SID if triggered by an incoming call, a Message SID if triggered by an incoming message, a Request SID if triggered by a REST API request, and so on. |
| `url` | string (uri) |  | The absolute URL of the resource. |
| `links` | object (uri-map) |  | The URLs of nested resources. |

## studio.v2.flow.execution.execution_context

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the ExecutionContext resource. |
| `context` | object |  | The current state of the Flow's Execution. As a flow executes, we save its state in this context. We save data that your widgets can access as variables in configuration fields or in text areas as variable substitution. |
| `flow_sid` | string |  | The SID of the Flow. |
| `execution_sid` | string |  | The SID of the context's Execution resource. |
| `url` | string (uri) |  | The absolute URL of the resource. |

## studio.v2.flow.execution.execution_step

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the ExecutionStep resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the ExecutionStep resource. |
| `flow_sid` | string |  | The SID of the Flow. |
| `execution_sid` | string |  | The SID of the Step's Execution resource. |
| `parent_step_sid` | string |  | The SID of the parent Step. |
| `name` | string |  | The event that caused the Flow to transition to the Step. |
| `context` | object |  | The current state of the Flow's Execution. As a flow executes, we save its state in this context. We save data that your widgets can access as variables in configuration fields or in text areas as variable substitution. |
| `transitioned_from` | string |  | The Widget that preceded the Widget for the Step. |
| `transitioned_to` | string |  | The Widget that will follow the Widget for the Step. |
| `type` | string |  | The type of the widget that was executed. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the resource. |
| `links` | object (uri-map) |  | The URLs of related resources. |

## studio.v2.flow.execution.execution_step.execution_step_context

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the ExecutionStepContext resource. |
| `context` | object |  | The current state of the Flow's Execution. As a flow executes, we save its state in this context. We save data that your widgets can access as variables in configuration fields or in text areas as variable substitution. |
| `execution_sid` | string |  | The SID of the context's Execution resource. |
| `flow_sid` | string |  | The SID of the Flow. |
| `step_sid` | string |  | The SID of the Step that the context is associated with. |
| `url` | string (uri) |  | The absolute URL of the resource. |

## studio.v2.flow.flow_revision

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Flow resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Flow resource. |
| `author_sid` | string |  | The SID of the User that created or last updated the Flow. |
| `friendly_name` | string |  | The string that you assigned to describe the Flow. |
| `definition` | object |  | JSON representation of flow definition. |
| `status` | `flow_revision_enum_status` |  |  |
| `revision` | integer |  | The latest revision number of the Flow's definition. |
| `commit_message` | string |  | Description of change made in the revision. |
| `valid` | boolean |  | Boolean if the flow definition is valid. |
| `errors` | array of |  | List of error in the flow definition. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the resource. |

## studio.v2.flow.test_user

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | Unique identifier of the flow. |
| `test_users` | array of string |  | List of test user identities that can test draft versions of the flow. |
| `url` | string (uri) |  | The URL of this resource. |

## studio.v2.flow_validate

| Field | Type | Required | Description |
|---|---|---|---|
| `valid` | boolean |  | Boolean if the flow definition is valid. |

