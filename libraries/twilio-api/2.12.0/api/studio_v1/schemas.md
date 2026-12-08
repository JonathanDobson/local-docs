# Twilio - Studio 1.0.0 — schemas

## engagement_enum_status

The status of the Engagement. Can be: `active` or `ended`.

Type: string enum: active, ended

## execution_enum_status

The status of the Execution. Can be: `active` or `ended`.

Type: string enum: active, ended

## flow_enum_status

The status of the Flow. Can be: `draft` or `published`.

Type: string enum: draft, published

## studio.v1.flow

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Flow resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Flow resource. |
| `friendly_name` | string |  | The string that you assigned to describe the Flow. |
| `status` | `flow_enum_status` |  |  |
| `version` | integer |  | The latest version number of the Flow's definition. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the resource. |
| `links` | object (uri-map) |  | The URLs of the Flow's nested resources. |

## studio.v1.flow.engagement

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Engagement resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Engagement resource. |
| `flow_sid` | string |  | The SID of the Flow. |
| `contact_sid` | string |  | The SID of the Contact. |
| `contact_channel_address` | string |  | The phone number, SIP address or Client identifier that triggered this Engagement. Phone numbers are in E.164 format (+16175551212). SIP addresses are formatted as `name@company.com`. Client identifiers are formatted `client:name`. |
| `context` | object |  | The current state of the execution flow. As your flow executes, we save the state in a flow context. Your widgets can access the data in the flow context as variables, either in configuration fields or in text areas as variable substitution. |
| `status` | `engagement_enum_status` |  |  |
| `date_created` | string (date-time) |  | The date and time in GMT when the Engagement was created in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the Engagement was updated in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the resource. |
| `links` | object (uri-map) |  | The URLs of the Engagement's nested resources. |

## studio.v1.flow.engagement.engagement_context

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the Account. |
| `context` | object |  | As your flow executes, we save the state in what's called the Flow Context. Any data in the flow context can be accessed by your widgets as variables, either in configuration fields or in text areas as variable substitution. |
| `engagement_sid` | string |  | The SID of the Engagement. |
| `flow_sid` | string |  | The SID of the Flow. |
| `url` | string (uri) |  | The URL of the resource. |

## studio.v1.flow.engagement.step

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Step resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Step resource. |
| `flow_sid` | string |  | The SID of the Flow. |
| `engagement_sid` | string |  | The SID of the Engagement. |
| `name` | string |  | The event that caused the Flow to transition to the Step. |
| `context` | object |  | The current state of the Flow's Execution. As a flow executes, we save its state in this context. We save data that your widgets can access as variables in configuration fields or in text areas as variable substitution. |
| `parent_step_sid` | string |  | The SID of the parent Step. |
| `transitioned_from` | string |  | The Widget that preceded the Widget for the Step. |
| `transitioned_to` | string |  | The Widget that will follow the Widget for the Step. |
| `type` | string |  | The type of the widget that was executed. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the resource. |
| `links` | object (uri-map) |  | The URLs of related resources. |

## studio.v1.flow.engagement.step.step_context

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the StepContext resource. |
| `context` | object |  | The current state of the Flow's Execution. As a flow executes, we save its state in this context. We save data that your widgets can access as variables in configuration fields or in text areas as variable substitution. |
| `engagement_sid` | string |  | The SID of the Engagement. |
| `flow_sid` | string |  | The SID of the Flow. |
| `step_sid` | string |  | The SID of the Step the context is associated with. |
| `url` | string (uri) |  | The absolute URL of the resource. |

## studio.v1.flow.execution

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Execution resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Execution resource. |
| `flow_sid` | string |  | The SID of the Flow. |
| `contact_sid` | string |  | The SID of the Contact. |
| `contact_channel_address` | string |  | The phone number, SIP address or Client identifier that triggered the Execution. Phone numbers are in E.164 format (e.g. +16175551212). SIP addresses are formatted as `name@company.com`. Client identifiers are formatted `client:name`. |
| `context` | object |  | The current state of the Flow's Execution. As a flow executes, we save its state in this context. We save data that your widgets can access as variables in configuration fields or in text areas as variable substitution. |
| `status` | `execution_enum_status` |  |  |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the resource. |
| `links` | object (uri-map) |  | The URLs of nested resources. |

## studio.v1.flow.execution.execution_context

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the ExecutionContext resource. |
| `context` | object |  | The current state of the Flow's Execution. As a flow executes, we save its state in this context. We save data that your widgets can access as variables in configuration fields or in text areas as variable substitution. |
| `flow_sid` | string |  | The SID of the Flow. |
| `execution_sid` | string |  | The SID of the context's Execution resource. |
| `url` | string (uri) |  | The absolute URL of the resource. |

## studio.v1.flow.execution.execution_step

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the ExecutionStep resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the ExecutionStep resource. |
| `flow_sid` | string |  | The SID of the Flow. |
| `execution_sid` | string |  | The SID of the Step's Execution resource. |
| `parent_step_sid` | string |  | This field shows the Step SID of the Widget in the parent Flow that started the Subflow. If this Step is not part of a Subflow execution, the value is null. |
| `name` | string |  | The event that caused the Flow to transition to the Step. |
| `context` | object |  | The current state of the Flow's Execution. As a flow executes, we save its state in this context. We save data that your widgets can access as variables in configuration fields or in text areas as variable substitution. |
| `transitioned_from` | string |  | The Widget that preceded the Widget for the Step. |
| `transitioned_to` | string |  | The Widget that will follow the Widget for the Step. |
| `type` | string |  | The type of the widget that was executed. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the resource. |
| `links` | object (uri-map) |  | The URLs of related resources. |

## studio.v1.flow.execution.execution_step.execution_step_context

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the ExecutionStepContext resource. |
| `context` | object |  | The current state of the Flow's Execution. As a flow executes, we save its state in this context. We save data that your widgets can access as variables in configuration fields or in text areas as variable substitution. |
| `execution_sid` | string |  | The SID of the context's Execution resource. |
| `flow_sid` | string |  | The SID of the Flow. |
| `step_sid` | string |  | The SID of the Step that the context is associated with. |
| `url` | string (uri) |  | The absolute URL of the resource. |

