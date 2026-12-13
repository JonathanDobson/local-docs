# Twilio - Proxy 1.0.0 — ProxyV1Session

## GET /v1/Services/{ServiceSid}/Sessions/{Sid}

operationId: `FetchSession`

Fetch a specific Session.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the parent [Service](https://www.twilio.com/docs/proxy/api/service) of the resource to fetch. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Session resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `proxy.v1.service.session` |

## POST /v1/Services/{ServiceSid}/Sessions/{Sid}

operationId: `UpdateSession`

Update a specific Session.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the parent [Service](https://www.twilio.com/docs/proxy/api/service) of the resource to update. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Session resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `DateExpiry` | string (date-time) |  | The [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date when the Session should expire. If this is value is present, it overrides the `ttl` value. |
| `Ttl` | integer |  | The time, in seconds, when the session will expire. The time is measured from the last Session create or the Session's last Interaction. |
| `Status` | `session_enum_status` |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `proxy.v1.service.session` |

## DELETE /v1/Services/{ServiceSid}/Sessions/{Sid}

operationId: `DeleteSession`

Delete a specific Session.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the parent [Service](https://www.twilio.com/docs/proxy/api/service) of the resource to delete. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Session resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Services/{ServiceSid}/Sessions

operationId: `ListSession`

Retrieve a list of all Sessions for the Service. A maximum of 100 records will be returned per page.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the parent [Service](https://www.twilio.com/docs/proxy/api/service) of the resource to read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services/{ServiceSid}/Sessions

operationId: `CreateSession`

Create a new Session

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the parent [Service](https://www.twilio.com/docs/proxy/api/service) resource. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `UniqueName` | string |  | An application-defined string that uniquely identifies the resource. This value must be 191 characters or fewer in length and be unique. **This value should not have PII.** |
| `DateExpiry` | string (date-time) |  | The [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date when the Session should expire. If this is value is present, it overrides the `ttl` value. |
| `Ttl` | integer |  | The time, in seconds, when the session will expire. The time is measured from the last Session create or the Session's last Interaction. |
| `Mode` | `session_enum_mode` |  |  |
| `Status` | `session_enum_status` |  |  |
| `Participants` | array of |  | The Participant objects to include in the new session. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `proxy.v1.service.session` |
