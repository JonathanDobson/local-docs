# Twilio - Intelligence 1.0.0 — schemas

## custom_operator_enum_availability

Custom Operator availability status. Possible values: internal, beta, public, retired.

Type: string enum: internal, beta, public, retired, general-availability, deprecated

## intelligence.v2.custom_operator

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique SID identifier of the Account the Custom Operator belongs to. |
| `sid` | string |  | A 34 character string that uniquely identifies this Custom Operator. |
| `friendly_name` | string |  | A human-readable name of this resource, up to 64 characters. |
| `description` | string |  | A human-readable description of this resource, longer than the friendly name. |
| `author` | string |  | The creator of the Custom Operator. Custom Operators can only be created by a Twilio Account. |
| `operator_type` | string |  | Operator Type for this Operator. References an existing Operator Type resource. |
| `version` | integer |  | Numeric Custom Operator version. Incremented with each update on the resource, used to ensure integrity when updating the Custom Operator. |
| `availability` | `custom_operator_enum_availability` |  |  |
| `config` | object |  | Operator configuration, following the schema defined by the Operator Type. Only available on Operators created by the Account. |
| `date_created` | string (date-time) |  | The date that this Custom Operator was created, given in ISO 8601 format. |
| `date_updated` | string (date-time) |  | The date that this Custom Operator was updated, given in ISO 8601 format. |
| `url` | string (uri) |  | The URL of this resource. |

## intelligence.v2.operator

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique SID identifier of the Account the Operator belongs to. |
| `sid` | string |  | A 34 character string that uniquely identifies this Operator. |
| `friendly_name` | string |  | A human-readable name of this resource, up to 64 characters. |
| `description` | string |  | A human-readable description of this resource, longer than the friendly name. |
| `author` | string |  | The creator of the Operator. Either Twilio or the creating Account. |
| `operator_type` | string |  | Operator Type for this Operator. References an existing Operator Type resource. |
| `version` | integer |  | Numeric Operator version. Incremented with each update on the resource, used to ensure integrity when updating the Operator. |
| `availability` | `operator_enum_availability` |  |  |
| `config` | object |  | Operator configuration, following the schema defined by the Operator Type. Only available on Custom Operators created by the Account. |
| `date_created` | string (date-time) |  | The date that this Operator was created, given in ISO 8601 format. |
| `date_updated` | string (date-time) |  | The date that this Operator was updated, given in ISO 8601 format. |
| `url` | string (uri) |  | The URL of this resource. |

## intelligence.v2.operator_attachment

| Field | Type | Required | Description |
|---|---|---|---|
| `service_sid` | string |  | The unique SID identifier of the Service. |
| `operator_sid` | string |  | The unique SID identifier of the Operator. |
| `url` | string (uri) |  | The URL of this resource. |

## intelligence.v2.operator_attachments

| Field | Type | Required | Description |
|---|---|---|---|
| `service_sid` | string |  | The unique SID identifier of the Service. |
| `operator_sids` | array of string |  | List of Operator SIDs attached to the service. Includes both Custom and Pre-built Operators. |
| `url` | string (uri) |  | The URL of this resource. |

## intelligence.v2.operator_type

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string |  | A unique name that references an Operator's Operator Type. |
| `sid` | string |  | A 34 character string that uniquely identifies this Operator Type. |
| `friendly_name` | string |  | A human-readable name of this resource, up to 64 characters. |
| `description` | string |  | A human-readable description of this resource, longer than the friendly name. |
| `docs_link` | string (uri) |  | Additional documentation for the Operator Type. |
| `output_type` | `operator_type_enum_output_type` |  |  |
| `supported_languages` | array of string |  | List of languages this Operator Type supports. |
| `provider` | `operator_type_enum_provider` |  |  |
| `availability` | `operator_type_enum_availability` |  |  |
| `configurable` | boolean |  | Operators can be created from configurable Operator Types. |
| `config_schema` | object |  | JSON Schema for configuring an Operator with this Operator Type. Following https://json-schema.org/ |
| `date_created` | string (date-time) |  | The date that this Operator Type was created, given in ISO 8601 format. |
| `date_updated` | string (date-time) |  | The date that this Operator Type was updated, given in ISO 8601 format. |
| `url` | string (uri) |  | The URL of this resource. |

## intelligence.v2.prebuilt_operator

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique SID identifier of the Account the Pre-built Operator belongs to. |
| `sid` | string |  | A 34 character string that uniquely identifies this Pre-built Operator. |
| `friendly_name` | string |  | A human-readable name of this resource, up to 64 characters. |
| `description` | string |  | A human-readable description of this resource, longer than the friendly name. |
| `author` | string |  | The creator of the Operator. Pre-built Operators can only be created by Twilio. |
| `operator_type` | string |  | Operator Type for this Operator. References an existing Operator Type resource. |
| `version` | integer |  | Numeric Operator version. Incremented with each update on the resource, used to ensure integrity when updating the Operator. |
| `availability` | `prebuilt_operator_enum_availability` |  |  |
| `config` | object |  | Operator configuration, following the schema defined by the Operator Type. Only available on Custom Operators created by the Account, will be empty for Pre-Built Operators. |
| `date_created` | string (date-time) |  | The date that this Pre-built Operator was created, given in ISO 8601 format. |
| `date_updated` | string (date-time) |  | The date that this Pre-built Operator was updated, given in ISO 8601 format. |
| `url` | string (uri) |  | The URL of this resource. |

## intelligence.v2.service

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique SID identifier of the Account the Service belongs to. |
| `auto_redaction` | boolean |  | Instructs the Speech Recognition service to automatically redact PII from all transcripts made on this service. |
| `media_redaction` | boolean |  | Instructs the Speech Recognition service to automatically redact PII from all transcripts media made on this service. The auto_redaction flag must be enabled, results in error otherwise. |
| `auto_transcribe` | boolean |  | Instructs the Speech Recognition service to automatically transcribe all recordings made on the account. |
| `data_logging` | boolean |  | Data logging allows Twilio to improve the quality of the speech recognition & language understanding services through using customer data to refine, fine tune and evaluate machine learning models. Note: Data logging cannot be activated via API, only via www.twilio.com, as it requires additional consent. |
| `date_created` | string (date-time) |  | The date that this Service was created, given in ISO 8601 format. |
| `date_updated` | string (date-time) |  | The date that this Service was updated, given in ISO 8601 format. |
| `friendly_name` | string |  | A human readable description of this resource, up to 64 characters. |
| `language_code` | string |  | The language code set during Service creation determines the Transcription language for all call recordings processed by that Service. The default is en-US if no language code is set. A Service can only support one language code, and it cannot be updated once it's set. |
| `sid` | string |  | A 34 character string that uniquely identifies this Service. |
| `unique_name` | string |  | Provides a unique and addressable name to be assigned to this Service, assigned by the developer, to be optionally used in addition to SID. |
| `url` | string (uri) |  | The URL of this resource. |
| `webhook_url` | string |  | The URL Twilio will request when executing the Webhook. |
| `webhook_http_method` | `service_enum_http_method` |  |  |
| `read_only_attached_operator_sids` | array of string |  | Operator sids attached to this service, read only |
| `version` | integer |  | The version number of this Service. |
| `encryption_credential_sid` | string |  | The unique SID identifier of the Public Key resource used to encrypt the sentences and operator results. |

## intelligence.v2.transcript

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique SID identifier of the Account. |
| `service_sid` | string |  | The unique SID identifier of the Service. |
| `sid` | string |  | A 34 character string that uniquely identifies this Transcript. |
| `date_created` | string (date-time) |  | The date that this Transcript was created, given in ISO 8601 format. |
| `date_updated` | string (date-time) |  | The date that this Transcript was updated, given in ISO 8601 format. |
| `status` | `transcript_enum_status` |  |  |
| `channel` | object |  | Media Channel describing Transcript Source and Participant Mapping |
| `data_logging` | boolean |  | Data logging allows Twilio to improve the quality of the speech recognition & language understanding services through using customer data to refine, fine tune and evaluate machine learning models. Note: Data logging cannot be activated via API, only via www.twilio.com, as it requires additional consent. |
| `language_code` | string |  | The default language code of the audio. |
| `customer_key` | string |  |  |
| `media_start_time` | string (date-time) |  | The date that this Transcript's media was started, given in ISO 8601 format. |
| `duration` | integer |  | The duration of this Transcript's source |
| `url` | string (uri) |  | The URL of this resource. |
| `redaction` | boolean |  | If the transcript has been redacted, a redacted alternative of the transcript will be available. |
| `encryption_credential_sid` | string |  | The unique SID identifier of the Public Key resource used to encrypt the sentences and operator results. |
| `links` | object (uri-map) |  |  |

## intelligence.v2.transcript.encrypted_operator_results

| Field | Type | Required | Description |
|---|---|---|---|
| `locations` | array of string (uri) |  | The locations of the encrypted operator results. |
| `transcript_sid` | string |  |  |
| `url` | string (uri) |  |  |

## intelligence.v2.transcript.encrypted_sentences

| Field | Type | Required | Description |
|---|---|---|---|
| `location` | string (uri) |  | The location of the encrypted sentences. |
| `transcript_sid` | string |  |  |
| `url` | string (uri) |  |  |

## intelligence.v2.transcript.media

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique SID identifier of the Account. |
| `media_url` | string (uri) |  | Downloadable URL for media, if stored in Twilio AI. |
| `service_sid` | string |  | The unique SID identifier of the Service. |
| `sid` | string |  | The unique SID identifier of the Transcript. |
| `url` | string (uri) |  | The URL of this resource. |

## intelligence.v2.transcript.operator_result

| Field | Type | Required | Description |
|---|---|---|---|
| `operator_type` | `operator_result_enum_operator_type` |  |  |
| `name` | string |  | The name of the applied Language Understanding. |
| `operator_sid` | string |  | A 34 character string that identifies this Language Understanding operator sid. |
| `extract_match` | boolean |  | Boolean to tell if extract Language Understanding Processing model matches results. |
| `match_probability` | number |  | Percentage of 'matching' class needed to consider a sentence matches |
| `normalized_result` | string |  | Normalized output of extraction stage which matches Label. |
| `utterance_results` | array of |  | List of mapped utterance object which matches sentences. |
| `utterance_match` | boolean |  | Boolean to tell if Utterance matches results. |
| `predicted_label` | string |  | The 'matching' class. This might be available on conversation classify model outputs. |
| `predicted_probability` | number |  | Percentage of 'matching' class needed to consider a sentence matches. |
| `label_probabilities` | object |  | The labels probabilities. This might be available on conversation classify model outputs. |
| `extract_results` | object |  | List of text extraction results. This might be available on classify-extract model outputs. |
| `text_generation_results` | object |  | Output of a text generation operator for example Conversation Sumamary. |
| `json_results` | object |  |  |
| `transcript_sid` | string |  | A 34 character string that uniquely identifies this Transcript. |
| `url` | string (uri) |  | The URL of this resource. |

## intelligence.v2.transcript.sentence

| Field | Type | Required | Description |
|---|---|---|---|
| `media_channel` | integer |  | The channel number. |
| `sentence_index` | integer |  | The index of the sentence in the transcript. |
| `start_time` | string |  | Offset from the beginning of the transcript when this sentence starts. |
| `end_time` | string |  | Offset from the beginning of the transcript when this sentence ends. |
| `transcript` | string |  | Transcript text. |
| `sid` | string |  | A 34 character string that uniquely identifies this Sentence. |
| `confidence` | string |  |  |
| `words` | array of |  | Detailed information for each of the words of the given Sentence. |

## operator_enum_availability

Operator availability status. Possible values: internal, beta, public, retired.

Type: string enum: internal, beta, public, deprecated, general-availability, retired

## operator_result_enum_operator_type

The type of the applied Language Understanding Operator. One of conversation-classify, utterance-classify, extract, extract-normalize, or pii-extract

Type: string enum: conversation-classify, utterance-classify, extract, extract-normalize, pii-extract, text-generation, json

## operator_type_enum_availability

Operator Type availability status. Possible values: internal, beta, general-availability, retired, deprecated.

Type: string enum: internal, beta, general-availability, retired, deprecated

## operator_type_enum_output_type

Operator Results for this Operator Type will follow this format. Possible values: text-classification, text-extraction, text-extraction-normalized, text-generation.

Type: string enum: text-classification, text-extraction, text-extraction-normalized, text-generation, json

## operator_type_enum_provider

Operators with this Operator Type are executed using this provider. Possible values: twilio, amazon, openai.

Type: string enum: twilio, amazon, openai

## prebuilt_operator_enum_availability

Operator availability status. Possible values: internal, beta, public, retired.

Type: string enum: internal, beta, public, retired, general-availability

## service_enum_http_method

The HTTP method for the Webhook. One of `GET` or `POST`.

Type: string enum: GET, POST, NULL

## transcript_enum_call_direction

Type: string enum: inbound, outbound, internal, unknown

## transcript_enum_status

The Status of this Transcript. One of `queued`, `in-progress`, `completed`, `failed` or `canceled`.

Type: string enum: queued, in-progress, completed, new, failed, canceled, error

