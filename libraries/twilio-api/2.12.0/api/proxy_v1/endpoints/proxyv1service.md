# Twilio - Proxy 1.0.0 — ProxyV1Service

## GET /v1/Services/{Sid}

operationId: `FetchService`

Fetch a specific Service.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Service resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `proxy.v1.service` |

## POST /v1/Services/{Sid}

operationId: `UpdateService`

Update a specific Service.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Service resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `UniqueName` | string |  | An application-defined string that uniquely identifies the resource. This value must be 191 characters or fewer in length and be unique. **This value should not have PII.** |
| `DefaultTtl` | integer |  | The default `ttl` value to set for Sessions created in the Service. The TTL (time to live) is measured in seconds after the Session's last create or last Interaction. The default value of `0` indicates an unlimited Session length. You can override a Session's default TTL value by setting its `ttl` value. |
| `CallbackUrl` | string (uri) |  | The URL we should call when the interaction status changes. |
| `GeoMatchLevel` | `service_enum_geo_match_level` |  |  |
| `NumberSelectionBehavior` | `service_enum_number_selection_behavior` |  |  |
| `InterceptCallbackUrl` | string (uri) |  | The URL we call on each interaction. If we receive a 403 status, we block the interaction; otherwise the interaction continues. |
| `OutOfSessionCallbackUrl` | string (uri) |  | The URL we should call when an inbound call or SMS action occurs on a closed or non-existent Session. If your server (or a Twilio [function](https://www.twilio.com/en-us/serverless/functions)) responds with valid [TwiML](https://www.twilio.com/docs/voice/twiml), we will process it. This means it is possible, for example, to play a message for a call, send an automated text message response, or redirect a call to another Phone Number. See [Out-of-Session Callback Response Guide](https://www.twilio.com/docs/proxy/out-session-callback-response-guide) for more information. |
| `ChatInstanceSid` | string |  | The SID of the Chat Service Instance managed by Proxy Service. The Chat Service enables Proxy to forward SMS and channel messages to this chat instance. This is a one-to-one relationship. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `proxy.v1.service` |

## DELETE /v1/Services/{Sid}

operationId: `DeleteService`

Delete a specific Service.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Service resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Services

operationId: `ListService`

Retrieve a list of all Services for Twilio Proxy. A maximum of 100 records will be returned per page.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services

operationId: `CreateService`

Create a new Service for Twilio Proxy

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `UniqueName` | string | yes | An application-defined string that uniquely identifies the resource. This value must be 191 characters or fewer in length and be unique. **This value should not have PII.** |
| `DefaultTtl` | integer |  | The default `ttl` value to set for Sessions created in the Service. The TTL (time to live) is measured in seconds after the Session's last create or last Interaction. The default value of `0` indicates an unlimited Session length. You can override a Session's default TTL value by setting its `ttl` value. |
| `CallbackUrl` | string (uri) |  | The URL we should call when the interaction status changes. |
| `GeoMatchLevel` | `service_enum_geo_match_level` |  |  |
| `NumberSelectionBehavior` | `service_enum_number_selection_behavior` |  |  |
| `InterceptCallbackUrl` | string (uri) |  | The URL we call on each interaction. If we receive a 403 status, we block the interaction; otherwise the interaction continues. |
| `OutOfSessionCallbackUrl` | string (uri) |  | The URL we should call when an inbound call or SMS action occurs on a closed or non-existent Session. If your server (or a Twilio [function](https://www.twilio.com/en-us/serverless/functions)) responds with valid [TwiML](https://www.twilio.com/docs/voice/twiml), we will process it. This means it is possible, for example, to play a message for a call, send an automated text message response, or redirect a call to another Phone Number. See [Out-of-Session Callback Response Guide](https://www.twilio.com/docs/proxy/out-session-callback-response-guide) for more information. |
| `ChatInstanceSid` | string |  | The SID of the Chat Service Instance managed by Proxy Service. The Chat Service enables Proxy to forward SMS and channel messages to this chat instance. This is a one-to-one relationship. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `proxy.v1.service` |
