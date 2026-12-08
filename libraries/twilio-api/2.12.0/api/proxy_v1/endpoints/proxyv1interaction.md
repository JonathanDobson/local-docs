# Twilio - Proxy 1.0.0 — ProxyV1Interaction

## GET /v1/Services/{ServiceSid}/Sessions/{SessionSid}/Interactions/{Sid}

operationId: `FetchInteraction`

Retrieve a list of Interactions for a given [Session](https://www.twilio.com/docs/proxy/api/session).

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the parent [Service](https://www.twilio.com/docs/proxy/api/service) of the resource to fetch. |
| `SessionSid` | path | string | yes | The SID of the parent [Session](https://www.twilio.com/docs/proxy/api/session) of the resource to fetch. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Interaction resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `proxy.v1.service.session.interaction` |

## DELETE /v1/Services/{ServiceSid}/Sessions/{SessionSid}/Interactions/{Sid}

operationId: `DeleteInteraction`

Delete a specific Interaction.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the parent [Service](https://www.twilio.com/docs/proxy/api/service) of the resource to delete. |
| `SessionSid` | path | string | yes | The SID of the parent [Session](https://www.twilio.com/docs/proxy/api/session) of the resource to delete. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Interaction resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Services/{ServiceSid}/Sessions/{SessionSid}/Interactions

operationId: `ListInteraction`

Retrieve a list of all Interactions for a Session. A maximum of 100 records will be returned per page.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the parent [Service](https://www.twilio.com/docs/proxy/api/service) to read the resources from. |
| `SessionSid` | path | string | yes | The SID of the parent [Session](https://www.twilio.com/docs/proxy/api/session) to read the resources from. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
