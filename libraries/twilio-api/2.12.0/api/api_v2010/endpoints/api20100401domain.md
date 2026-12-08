# Twilio - Api 1.0.0 — Api20100401Domain

## GET /2010-04-01/Accounts/{AccountSid}/SIP/Domains.json

operationId: `ListSipDomain`

Retrieve a list of domains belonging to the account used to make the request

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the SipDomain resources to read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /2010-04-01/Accounts/{AccountSid}/SIP/Domains.json

operationId: `CreateSipDomain`

Create a new Domain

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that will create the resource. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `DomainName` | string | yes | The unique address you reserve on Twilio to which you route your SIP traffic. Domain names can contain letters, digits, and "-" and must end with `sip.twilio.com`. |
| `FriendlyName` | string |  | A descriptive string that you created to describe the resource. It can be up to 64 characters long. |
| `VoiceUrl` | string (uri) |  | The URL we should when the domain receives a call. |
| `VoiceMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `voice_url`. Can be: `GET` or `POST`. |
| `VoiceFallbackUrl` | string (uri) |  | The URL that we should call when an error occurs while retrieving or executing the TwiML from `voice_url`. |
| `VoiceFallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `voice_fallback_url`. Can be: `GET` or `POST`. |
| `VoiceStatusCallbackUrl` | string (uri) |  | The URL that we should call to pass status parameters (such as call ended) to your application. |
| `VoiceStatusCallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `voice_status_callback_url`. Can be: `GET` or `POST`. |
| `SipRegistration` | boolean |  | Whether to allow SIP Endpoints to register with the domain to receive calls. Can be `true` or `false`. `true` allows SIP Endpoints to register with the domain to receive calls, `false` does not. |
| `EmergencyCallingEnabled` | boolean |  | Whether emergency calling is enabled for the domain. If enabled, allows emergency calls on the domain from phone numbers with validated addresses. |
| `Secure` | boolean |  | Whether secure SIP is enabled for the domain. If enabled, TLS will be enforced and SRTP will be negotiated on all incoming calls to this sip domain. |
| `ByocTrunkSid` | string |  | The SID of the BYOC Trunk(Bring Your Own Carrier) resource that the Sip Domain will be associated with. |
| `EmergencyCallerSid` | string |  | Whether an emergency caller sid is configured for the domain. If present, this phone number will be used as the callback for the emergency call. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `api.v2010.account.sip.sip_domain` |

## GET /2010-04-01/Accounts/{AccountSid}/SIP/Domains/{Sid}.json

operationId: `FetchSipDomain`

Fetch an instance of a Domain

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the SipDomain resource to fetch. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the SipDomain resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.sip.sip_domain` |

## POST /2010-04-01/Accounts/{AccountSid}/SIP/Domains/{Sid}.json

operationId: `UpdateSipDomain`

Update the attributes of a domain

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the SipDomain resource to update. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the SipDomain resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | A descriptive string that you created to describe the resource. It can be up to 64 characters long. |
| `VoiceFallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `voice_fallback_url`. Can be: `GET` or `POST`. |
| `VoiceFallbackUrl` | string (uri) |  | The URL that we should call when an error occurs while retrieving or executing the TwiML requested by `voice_url`. |
| `VoiceMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `voice_url` |
| `VoiceStatusCallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `voice_status_callback_url`. Can be: `GET` or `POST`. |
| `VoiceStatusCallbackUrl` | string (uri) |  | The URL that we should call to pass status parameters (such as call ended) to your application. |
| `VoiceUrl` | string (uri) |  | The URL we should call when the domain receives a call. |
| `SipRegistration` | boolean |  | Whether to allow SIP Endpoints to register with the domain to receive calls. Can be `true` or `false`. `true` allows SIP Endpoints to register with the domain to receive calls, `false` does not. |
| `DomainName` | string |  | The unique address you reserve on Twilio to which you route your SIP traffic. Domain names can contain letters, digits, and "-" and must end with `sip.twilio.com`. |
| `EmergencyCallingEnabled` | boolean |  | Whether emergency calling is enabled for the domain. If enabled, allows emergency calls on the domain from phone numbers with validated addresses. |
| `Secure` | boolean |  | Whether secure SIP is enabled for the domain. If enabled, TLS will be enforced and SRTP will be negotiated on all incoming calls to this sip domain. |
| `ByocTrunkSid` | string |  | The SID of the BYOC Trunk(Bring Your Own Carrier) resource that the Sip Domain will be associated with. |
| `EmergencyCallerSid` | string |  | Whether an emergency caller sid is configured for the domain. If present, this phone number will be used as the callback for the emergency call. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.sip.sip_domain` |

## DELETE /2010-04-01/Accounts/{AccountSid}/SIP/Domains/{Sid}.json

operationId: `DeleteSipDomain`

Delete an instance of a Domain

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the SipDomain resources to delete. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the SipDomain resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
