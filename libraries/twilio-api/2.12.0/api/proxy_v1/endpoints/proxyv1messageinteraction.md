# Twilio - Proxy 1.0.0 — ProxyV1MessageInteraction

## GET /v1/Services/{ServiceSid}/Sessions/{SessionSid}/Participants/{ParticipantSid}/MessageInteractions

operationId: `ListMessageInteraction`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the parent [Service](https://www.twilio.com/docs/proxy/api/service) to read the resources from. |
| `SessionSid` | path | string | yes | The SID of the parent [Session](https://www.twilio.com/docs/proxy/api/session) to read the resources from. |
| `ParticipantSid` | path | string | yes | The SID of the [Participant](https://www.twilio.com/docs/proxy/api/participant) to read the resources from. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services/{ServiceSid}/Sessions/{SessionSid}/Participants/{ParticipantSid}/MessageInteractions

operationId: `CreateMessageInteraction`

Create a new message Interaction to send directly from your system to one [Participant](https://www.twilio.com/docs/proxy/api/participant).  The `inbound` properties for the Interaction will always be empty.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the parent [Service](https://www.twilio.com/docs/proxy/api/service) resource. |
| `SessionSid` | path | string | yes | The SID of the parent [Session](https://www.twilio.com/docs/proxy/api/session) resource. |
| `ParticipantSid` | path | string | yes | The SID of the [Participant](https://www.twilio.com/docs/proxy/api/participant) resource. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Body` | string |  | The message to send to the participant |
| `MediaUrl` | array of string (uri) |  | Reserved. Not currently supported. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `proxy.v1.service.session.participant.message_interaction` |

## GET /v1/Services/{ServiceSid}/Sessions/{SessionSid}/Participants/{ParticipantSid}/MessageInteractions/{Sid}

operationId: `FetchMessageInteraction`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the parent [Service](https://www.twilio.com/docs/proxy/api/service) of the resource to fetch. |
| `SessionSid` | path | string | yes | The SID of the parent [Session](https://www.twilio.com/docs/proxy/api/session) of the resource to fetch. |
| `ParticipantSid` | path | string | yes | The SID of the [Participant](https://www.twilio.com/docs/proxy/api/participant) resource. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the MessageInteraction resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `proxy.v1.service.session.participant.message_interaction` |
