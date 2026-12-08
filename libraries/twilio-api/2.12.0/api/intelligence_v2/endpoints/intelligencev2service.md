# Twilio - Intelligence 1.0.0 — IntelligenceV2Service

## GET /v2/Services

operationId: `ListService`

Retrieves a list of all Services for an account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v2/Services

operationId: `CreateService`

Create a new Service for the given Account

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `UniqueName` | string | yes | Provides a unique and addressable name to be assigned to this Service, assigned by the developer, to be optionally used in addition to SID. |
| `AutoTranscribe` | boolean |  | Instructs the Speech Recognition service to automatically transcribe all recordings made on the account. |
| `DataLogging` | boolean |  | Data logging allows Twilio to improve the quality of the speech recognition & language understanding services through using customer data to refine, fine tune and evaluate machine learning models. Note: Data logging cannot be activated via API, only via www.twilio.com, as it requires additional consent. |
| `FriendlyName` | string |  | A human readable description of this resource, up to 64 characters. |
| `LanguageCode` | string |  | The language code set during Service creation determines the Transcription language for all call recordings processed by that Service. The default is en-US if no language code is set. A Service can only support one language code, and it cannot be updated once it's set. |
| `AutoRedaction` | boolean |  | Instructs the Speech Recognition service to automatically redact PII from all transcripts made on this service. |
| `MediaRedaction` | boolean |  | Instructs the Speech Recognition service to automatically redact PII from all transcripts media made on this service. The auto_redaction flag must be enabled, results in error otherwise. |
| `WebhookUrl` | string |  | The URL Twilio will request when executing the Webhook. |
| `WebhookHttpMethod` | `service_enum_http_method` |  |  |
| `EncryptionCredentialSid` | string |  | The unique SID identifier of the Public Key resource used to encrypt the sentences and operator results. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `intelligence.v2.service` |

## GET /v2/Services/{Sid}

operationId: `FetchService`

Fetch a specific Service.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this Service. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `intelligence.v2.service` |

## POST /v2/Services/{Sid}

operationId: `UpdateService`

Update a specific Service.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this Service. |
| `If-Match` | header | string |  | The If-Match HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `AutoTranscribe` | boolean |  | Instructs the Speech Recognition service to automatically transcribe all recordings made on the account. |
| `DataLogging` | boolean |  | Data logging allows Twilio to improve the quality of the speech recognition & language understanding services through using customer data to refine, fine tune and evaluate machine learning models. Note: Data logging cannot be activated via API, only via www.twilio.com, as it requires additional consent. |
| `FriendlyName` | string |  | A human readable description of this resource, up to 64 characters. |
| `UniqueName` | string |  | Provides a unique and addressable name to be assigned to this Service, assigned by the developer, to be optionally used in addition to SID. |
| `AutoRedaction` | boolean |  | Instructs the Speech Recognition service to automatically redact PII from all transcripts made on this service. |
| `MediaRedaction` | boolean |  | Instructs the Speech Recognition service to automatically redact PII from all transcripts media made on this service. The auto_redaction flag must be enabled, results in error otherwise. |
| `WebhookUrl` | string |  | The URL Twilio will request when executing the Webhook. |
| `WebhookHttpMethod` | `service_enum_http_method` |  |  |
| `EncryptionCredentialSid` | string |  | The unique SID identifier of the Public Key resource used to encrypt the sentences and operator results. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `intelligence.v2.service` |

## DELETE /v2/Services/{Sid}

operationId: `DeleteService`

Delete a specific Service.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this Service. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
