# Twilio Conversational Intelligence API v3 — Configurations

## GET /v3/ControlPlane/Configurations

operationId: `ListConfigurations`

Retrieve a list of Intelligence Configurations

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer |  | The maximum number of resources to return |
| `pageToken` | query | string |  | Token for pagination |

| Response | Description | Body |
|---|---|---|
| 200 | An array of Intelligence Configurations. | object |
| 429 | Too Many requests (rate limit exceeded for request originating from public API) | object |
| 500 | Internal server error | object |

## POST /v3/ControlPlane/Configurations

operationId: `CreateConfiguration`

Create an Intelligence Configuration

Create an Intelligence Configuration to control how and when language operators analyze conversations.

You must include the `rules` field in the request. You can pass an empty array (`"rules": []`), but an Intelligence Configuration with an empty `rules` array doesn't execute any language operators. To add rules later, make a `PUT /v3/ControlPlane/Configurations/{id}` request.

After creating an Intelligence Configuration, you must attach it to a Conversations Configuration by using the Conversations API.

Request body (application/json): object

| Field | Type | Required | Description |
|---|---|---|---|
| `displayName` | string | yes | The display name of the Intelligence Configuration describing its purpose. |
| `description` | string |  | The description of the Intelligence Configuration further explaining its purpose. |
| `rules` | array of `RuleCreationRequestPayload` | yes | List of Intelligence Configuration Rules that govern when and how Language Operators run. Each Rule represents a bundle of Operators, Triggers, Context, and Actions to be executed by the Intelligence Configuration on a Conversation. A maximum of five (5) Rules are allowed per Intelligence Configuration. To create an Intelligence Configuration without any Rules configured yet, pass an empty array (`"rules": []`). The Configuration will not execute any Language Operators until at least one Rule has been added. |

| Response | Description | Body |
|---|---|---|
| 201 | Intelligence Configuration resource created. | object |
| 400 | Bad request | object |
| 429 | Too Many requests (rate limit exceeded for request originating from public API) | object |
| 500 | Internal server error | object |

## GET /v3/ControlPlane/Configurations/{id}

operationId: `FetchConfiguration`

Retrieve an Intelligence Configuration

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string | yes | The unique identifier of the Intelligence Configuration. |

| Response | Description | Body |
|---|---|---|
| 200 | A single Intelligence Configuration resource. | object |
| 404 | Resource not found | object |
| 500 | Internal server error | object |

## PUT /v3/ControlPlane/Configurations/{id}

operationId: `UpdateConfiguration`

Update an Intelligence Configuration

Update an Intelligence Configuration, including its metadata and rules. The request must include all required fields.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string | yes | The unique identifier of the Intelligence Configuration. |

Request body (application/json): object

| Field | Type | Required | Description |
|---|---|---|---|
| `displayName` | string | yes | The display name of the Intelligence Configuration describing its purpose. |
| `description` | string |  | The description of the Intelligence Configuration further explaining its purpose. |
| `rules` | array of `RuleUpdateRequestPayload` | yes | List of Intelligence Configuration Rules that govern when and how Language Operators run. Each Rule represents a bundle of Operators, Triggers, Context, and Actions to be executed by the Intelligence Configuration on a Conversation. A maximum of five (5) Rules are allowed per Intelligence Configuration. |

| Response | Description | Body |
|---|---|---|
| 200 | Intelligence configuration resource updated. | object |
| 400 | Bad request | object |
| 404 | Resource not found | object |
| 500 | Internal server error | object |

## DELETE /v3/ControlPlane/Configurations/{id}

operationId: `DeleteConfiguration`

Delete an Intelligence Configuration

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string | yes | The unique identifier of the Intelligence Configuration. |

| Response | Description | Body |
|---|---|---|
| 204 | Intelligence Configuration resource deleted. |  |
| 404 | Resource not found | object |
| 500 | Internal server error | object |
