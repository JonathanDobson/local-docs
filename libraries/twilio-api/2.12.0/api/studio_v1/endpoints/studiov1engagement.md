# Twilio - Studio 1.0.0 — StudioV1Engagement

## GET /v1/Flows/{FlowSid}/Engagements

operationId: `ListEngagement`

Retrieve a list of all Engagements for the Flow.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `FlowSid` | path | string | yes | The SID of the Flow to read Engagements from. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Flows/{FlowSid}/Engagements

operationId: `CreateEngagement`

Triggers a new Engagement for the Flow

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `FlowSid` | path | string | yes | The SID of the Flow. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `To` | string (phone-number) | yes | The Contact phone number to start a Studio Flow Engagement, available as variable `{{contact.channel.address}}`. |
| `From` | string (phone-number) | yes | The Twilio phone number to send messages or initiate calls from during the Flow Engagement. Available as variable `{{flow.channel.address}}` |
| `Parameters` | object |  | A JSON string we will add to your flow's context and that you can access as variables inside your flow. For example, if you pass in `Parameters={'name':'Zeke'}` then inside a widget you can reference the variable `{{flow.data.name}}` which will return the string 'Zeke'. Note: the JSON value must explicitly be passed as a string, not as a hash object. Depending on your particular HTTP library, you may need to add quotes or URL encode your JSON string. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `studio.v1.flow.engagement` |

## GET /v1/Flows/{FlowSid}/Engagements/{Sid}

operationId: `FetchEngagement`

Retrieve an Engagement

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `FlowSid` | path | string | yes | The SID of the Flow. |
| `Sid` | path | string | yes | The SID of the Engagement resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `studio.v1.flow.engagement` |

## DELETE /v1/Flows/{FlowSid}/Engagements/{Sid}

operationId: `DeleteEngagement`

Delete this Engagement and all Steps relating to it.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `FlowSid` | path | string | yes | The SID of the Flow to delete Engagements from. |
| `Sid` | path | string | yes | The SID of the Engagement resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
