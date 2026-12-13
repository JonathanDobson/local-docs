# Twilio - Proxy 1.0.0 — ProxyV1Participant

## GET /v1/Services/{ServiceSid}/Sessions/{SessionSid}/Participants/{Sid}

operationId: `FetchParticipant`

Fetch a specific Participant.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the parent [Service](https://www.twilio.com/docs/proxy/api/service) of the resource to fetch. |
| `SessionSid` | path | string | yes | The SID of the parent [Session](https://www.twilio.com/docs/proxy/api/session) of the resource to fetch. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Participant resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `proxy.v1.service.session.participant` |

## DELETE /v1/Services/{ServiceSid}/Sessions/{SessionSid}/Participants/{Sid}

operationId: `DeleteParticipant`

Delete a specific Participant. This is a soft-delete. The participant remains associated with the session and cannot be re-added. Participants are only permanently deleted when the [Session](https://www.twilio.com/docs/proxy/api/session) is deleted.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the parent [Service](https://www.twilio.com/docs/proxy/api/service) of the resource to delete. |
| `SessionSid` | path | string | yes | The SID of the parent [Session](https://www.twilio.com/docs/proxy/api/session) of the resource to delete. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Participant resource to delete. |

| Response | Description | Body |
|---|---|---|
| 200 | The resource was deleted successfully. |  |

## GET /v1/Services/{ServiceSid}/Sessions/{SessionSid}/Participants

operationId: `ListParticipant`

Retrieve a list of all Participants in a Session.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the parent [Service](https://www.twilio.com/docs/proxy/api/service) of the resources to read. |
| `SessionSid` | path | string | yes | The SID of the parent [Session](https://www.twilio.com/docs/proxy/api/session) of the resources to read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services/{ServiceSid}/Sessions/{SessionSid}/Participants

operationId: `CreateParticipant`

Add a new Participant to the Session

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the parent [Service](https://www.twilio.com/docs/proxy/api/service) resource. |
| `SessionSid` | path | string | yes | The SID of the parent [Session](https://www.twilio.com/docs/proxy/api/session) resource. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Identifier` | string | yes | The phone number of the Participant. |
| `FriendlyName` | string |  | The string that you assigned to describe the participant. This value must be 255 characters or fewer. **This value should not have PII.** |
| `ProxyIdentifier` | string |  | The proxy phone number to use for the Participant. If not specified, Proxy will select a number from the pool. |
| `ProxyIdentifierSid` | string |  | The SID of the Proxy Identifier to assign to the Participant. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `proxy.v1.service.session.participant` |
