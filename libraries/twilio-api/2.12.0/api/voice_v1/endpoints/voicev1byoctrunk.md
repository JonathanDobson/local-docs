# Twilio - Voice 1.0.0 — VoiceV1ByocTrunk

## GET /v1/ByocTrunks

operationId: `ListByocTrunk`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/ByocTrunks

operationId: `CreateByocTrunk`

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | A descriptive string that you create to describe the resource. It is not unique and can be up to 255 characters long. |
| `VoiceUrl` | string (uri) |  | The URL we should call when the BYOC Trunk receives a call. |
| `VoiceMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `voice_url`. Can be: `GET` or `POST`. |
| `VoiceFallbackUrl` | string (uri) |  | The URL that we should call when an error occurs while retrieving or executing the TwiML from `voice_url`. |
| `VoiceFallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `voice_fallback_url`. Can be: `GET` or `POST`. |
| `StatusCallbackUrl` | string (uri) |  | The URL that we should call to pass status parameters (such as call ended) to your application. |
| `StatusCallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `status_callback_url`. Can be: `GET` or `POST`. |
| `CnamLookupEnabled` | boolean |  | Whether Caller ID Name (CNAM) lookup is enabled for the trunk. If enabled, all inbound calls to the BYOC Trunk from the United States and Canada automatically perform a CNAM Lookup and display Caller ID data on your phone. See [CNAM Lookups](https://www.twilio.com/docs/sip-trunking#CNAM) for more information. |
| `ConnectionPolicySid` | string |  | The SID of the Connection Policy that Twilio will use when routing traffic to your communications infrastructure. |
| `FromDomainSid` | string |  | The SID of the SIP Domain that should be used in the `From` header of originating calls sent to your SIP infrastructure. If your SIP infrastructure allows users to "call back" an incoming call, configure this with a [SIP Domain](https://www.twilio.com/docs/voice/api/sending-sip) to ensure proper routing. If not configured, the from domain will default to "sip.twilio.com". |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `voice.v1.byoc_trunk` |

## GET /v1/ByocTrunks/{Sid}

operationId: `FetchByocTrunk`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the BYOC Trunk resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `voice.v1.byoc_trunk` |

## POST /v1/ByocTrunks/{Sid}

operationId: `UpdateByocTrunk`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the BYOC Trunk resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | A descriptive string that you create to describe the resource. It is not unique and can be up to 255 characters long. |
| `VoiceUrl` | string (uri) |  | The URL we should call when the BYOC Trunk receives a call. |
| `VoiceMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `voice_url` |
| `VoiceFallbackUrl` | string (uri) |  | The URL that we should call when an error occurs while retrieving or executing the TwiML requested by `voice_url`. |
| `VoiceFallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `voice_fallback_url`. Can be: `GET` or `POST`. |
| `StatusCallbackUrl` | string (uri) |  | The URL that we should call to pass status parameters (such as call ended) to your application. |
| `StatusCallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `status_callback_url`. Can be: `GET` or `POST`. |
| `CnamLookupEnabled` | boolean |  | Whether Caller ID Name (CNAM) lookup is enabled for the trunk. If enabled, all inbound calls to the BYOC Trunk from the United States and Canada automatically perform a CNAM Lookup and display Caller ID data on your phone. See [CNAM Lookups](https://www.twilio.com/docs/sip-trunking#CNAM) for more information. |
| `ConnectionPolicySid` | string |  | The SID of the Connection Policy that Twilio will use when routing traffic to your communications infrastructure. |
| `FromDomainSid` | string |  | The SID of the SIP Domain that should be used in the `From` header of originating calls sent to your SIP infrastructure. If your SIP infrastructure allows users to "call back" an incoming call, configure this with a [SIP Domain](https://www.twilio.com/docs/voice/api/sending-sip) to ensure proper routing. If not configured, the from domain will default to "sip.twilio.com". |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `voice.v1.byoc_trunk` |

## DELETE /v1/ByocTrunks/{Sid}

operationId: `DeleteByocTrunk`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the BYOC Trunk resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
