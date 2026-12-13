# Twilio - Insights 1.0.0 — schemas

## annotation_enum_answered_by

Type: string enum: unknown_answered_by, human, machine

## annotation_enum_connectivity_issue

Type: string enum: unknown_connectivity_issue, no_connectivity_issue, invalid_number, caller_id, dropped_call, number_reachability

## annotation_enum_quality_issues

Type: string enum: unknown_quality_issue, no_quality_issue, low_volume, choppy_robotic, echo, dtmf, latency, owa, static_noise

## base_relay_data

| Field | Type | Required | Description |
|---|---|---|---|
| `session_id` | string | yes | Session id of the conversation relay. |
| `sequence_number` | integer | yes | Sequence number of the event. |

## call_summaries_enum_answered_by

Type: string enum: unknown, machine_start, machine_end_beep, machine_end_silence, machine_end_other, human, fax

## call_summaries_enum_call_direction

Type: string enum: outbound_api, outbound_dial, inbound, trunking_originating, trunking_terminating

## call_summaries_enum_call_state

Type: string enum: ringing, completed, busy, fail, noanswer, canceled, answered, undialed

## call_summaries_enum_call_type

Type: string enum: carrier, sip, trunking, client, whatsapp

## call_summaries_enum_processing_state

Type: string enum: complete, partial

## call_summaries_enum_processing_state_request

Type: string enum: completed, started, partial, all

## call_summaries_enum_sort_by

Type: string enum: start_time, end_time

## call_summary_agent_session_summary

| Field | Type | Required | Description |
|---|---|---|---|
| `session_id` | string |  |  |
| `tts_latency_ms` | `call_summary_crelay_rate_stats` |  |  |
| `stt_latency_ms` | `call_summary_crelay_rate_stats` |  |  |
| `network_latency_ms` | `call_summary_crelay_rate_stats` |  |  |
| `time_to_first_audio_ms` | `call_summary_crelay_rate_stats` |  |  |
| `application_latency_ms` | `call_summary_crelay_rate_stats` |  |  |
| `tokens` | `call_summary_crelay_token_stats` |  |  |
| `words` | `call_summary_crelay_word_stats` |  |  |
| `turns` | integer |  |  |
| `interruptions` | `call_summary_crelay_interruptions` |  |  |
| `session_state` | `call_summary_crelay_session_state` |  |  |

## call_summary_crelay_interruptions

| Field | Type | Required | Description |
|---|---|---|---|
| `customer_to_agent` | integer |  |  |
| `agent_to_customer` | integer |  |  |

## call_summary_crelay_rate_stats

| Field | Type | Required | Description |
|---|---|---|---|
| `min` | number (float) |  |  |
| `max` | number (float) |  |  |
| `avg` | number (float) |  |  |

## call_summary_crelay_session_state

Type: string enum: unknown, failure, ended, hung_up

## call_summary_crelay_token_stats

| Field | Type | Required | Description |
|---|---|---|---|
| `total` | integer |  |  |
| `tokens_per_second` | `call_summary_crelay_rate_stats` |  |  |

## call_summary_crelay_word_stats

| Field | Type | Required | Description |
|---|---|---|---|
| `total` | integer |  |  |
| `words_per_minute` | `call_summary_crelay_rate_stats` |  |  |

## call_wrap_up_event

| Field | Type | Required | Description |
|---|---|---|---|
| `duration_in_seconds` | integer |  | Duration in seconds. |
| `end_status` | string enum: unknown, failure, ended, hung_up |  | End status of the call wrap up event. |

## call_wrap_up_relay_data

| Field | Type | Required | Description |
|---|---|---|---|
| `session_id` | string | yes | Session id of the conversation relay. |
| `sequence_number` | integer | yes | Sequence number of the event. |
| `call_wrap_up` | `call_wrap_up_event` | yes |  |

## conference_enum_conference_end_reason

Type: string enum: last_participant_left, conference_ended_via_api, participant_with_end_conference_on_exit_left, last_participant_kicked, participant_with_end_conference_on_exit_kicked

## conference_enum_conference_status

Type: string enum: in_progress, not_started, completed, summary_timeout

## conference_enum_processing_state

Type: string enum: complete, in_progress, timeout

## conference_enum_region

Type: string enum: us1, us2, au1, br1, ie1, jp1, sg1, de1, in1

## conference_enum_tag

Type: string enum: invalid_requested_region, duplicate_identity, start_failure, region_configuration_issues, quality_warnings, participant_behavior_issues, high_packet_loss, high_jitter, high_latency, low_mos, detected_silence, no_concurrent_participants

## conference_participant_enum_call_direction

Type: string enum: inbound, outbound

## conference_participant_enum_call_status

Type: string enum: answered, completed, busy, fail, noanswer, ringing, canceled

## conference_participant_enum_call_type

Type: string enum: carrier, client, sip

## conference_participant_enum_jitter_buffer_size

Type: string enum: large, small, medium, off

## conference_participant_enum_processing_state

Type: string enum: complete, in_progress, timeout

## conference_participant_enum_region

Type: string enum: us1, us2, au1, br1, ie1, jp1, sg1, de1, in1

## configuration_event

| Field | Type | Required | Description |
|---|---|---|---|
| `configurations` | object |  | Key-value pairs for configuration settings. |
| `languages` | object |  | Key-value pairs for language configurations. |

## configurations_relay_data

| Field | Type | Required | Description |
|---|---|---|---|
| `session_id` | string | yes | Session id of the conversation relay. |
| `sequence_number` | integer | yes | Sequence number of the event. |
| `configurations` | `configuration_event` | yes |  |

## error_event

| Field | Type | Required | Description |
|---|---|---|---|
| `error_code` | integer (int32) |  | Error code. |
| `message` | string |  | Error message. |

## error_relay_data

| Field | Type | Required | Description |
|---|---|---|---|
| `session_id` | string | yes | Session id of the conversation relay. |
| `sequence_number` | integer | yes | Sequence number of the event. |
| `error` | `error_event` | yes |  |

## event_enum_level

Type: string enum: UNKNOWN, DEBUG, INFO, WARNING, ERROR

## event_enum_twilio_edge

Type: string enum: unknown_edge, carrier_edge, sip_edge, sdk_edge, client_edge

## insights.v1.account_settings

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique SID identifier of the Account. |
| `advanced_features` | boolean |  | A boolean flag indicating whether Advanced Features for Voice Insights are enabled. |
| `voice_trace` | boolean |  | A boolean flag indicating whether Voice Trace is enabled. |
| `url` | string (uri) |  | The URL of this resource. |

## insights.v1.call

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  |  |
| `url` | string (uri) |  |  |
| `links` | object (uri-map) |  |  |

## insights.v1.call.annotation

| Field | Type | Required | Description |
|---|---|---|---|
| `call_sid` | string |  | The unique SID identifier of the Call. |
| `account_sid` | string |  | The unique SID identifier of the Account. |
| `answered_by` | `annotation_enum_answered_by` |  | Specifies which entity answered the call as determined by Answering Machine Detection. Possible enumerated values, one of: `human`, `machine`. `human` indicates the call was answered by a person. `machine` indicates the call was answered by an answering machine. |
| `connectivity_issue` | `annotation_enum_connectivity_issue` |  | Specifies if the call had any connectivity issues. One of `no_connectivity_issue`, `invalid_number`, `caller_id`, `dropped_call`, or `number_reachability`. |
| `quality_issues` | array of string |  | Specifies if the call had any subjective quality issues. Possible values are one or more of `no_quality_issue`, `low_volume`, `choppy_robotic`, `echo`, `dtmf`, `latency`, `owa`, or `static_noise`. |
| `spam` | boolean |  | Specifies if the call was a spam call. Use this to provide feedback on whether calls placed from your account were marked as spam, or if inbound calls received by your account were unwanted spam. Is of type Boolean: true, false. Use true if the call was a spam call. |
| `call_score` | integer |  | Specifies the Call Score, if available. This is of type integer. Use a range of 1-5 to indicate the call experience score, with the following mapping as a reference for rating the call [5: Excellent, 4: Good, 3 : Fair, 2 : Poor, 1: Bad]. |
| `comment` | string |  | Specifies any comments pertaining to the call. Twilio does not treat this field as PII, so no PII should be included in comments. |
| `incident` | string |  | Incident or support ticket associated with this call. The `incident` property is of type string with a maximum character limit of 100. Twilio does not treat this field as PII, so no PII should be included in `incident`. |
| `url` | string (uri) |  |  |

## insights.v1.call.event

| Field | Type | Required | Description |
|---|---|---|---|
| `timestamp` | string |  | Event time. |
| `call_sid` | string |  | The unique SID identifier of the Call. |
| `account_sid` | string |  | The unique SID identifier of the Account. |
| `edge` | `event_enum_twilio_edge` |  | The Edge of this Event. One of `unknown_edge`, `carrier_edge`, `sip_edge`, `sdk_edge` or `client_edge`. |
| `group` | string |  | Event group. |
| `level` | `event_enum_level` |  | The Level of this Event. One of `UNKNOWN`, `DEBUG`, `INFO`, `WARNING` or `ERROR`. |
| `name` | string |  | Event name. |
| `carrier_edge` | object |  | `object` Represents the connection between Twilio and our immediate carrier partners. The events here describe the call lifecycle as reported by Twilio's carrier media gateways. See [Details: Call Summary](https://www.twilio.com/docs/voice/voice-insights/api/call/details-call-summary#edges-and-their-properties) for the object properties. |
| `sip_edge` | object |  | `object` Represents the Twilio media gateway for SIP interface and SIP trunking calls. The events here describe the call lifecycle as reported by Twilio's public media gateways. See [Details: Call Summary](https://www.twilio.com/docs/voice/voice-insights/api/call/details-call-summary#edges-and-their-properties) for the object properties. |
| `sdk_edge` | object |  | `object` Represents the Voice SDK running locally in the browser or in the Android/iOS application. The events here are emitted by the Voice SDK in response to certain call progress events, network changes, or call quality conditions. See [Details: Call Summary](https://www.twilio.com/docs/voice/voice-insights/api/call/details-call-summary#edges-and-their-properties) for the object properties. |
| `client_edge` | object |  | `object` Represents the Twilio media gateway for Client calls. The events here describe the call lifecycle as reported by Twilio's Voice SDK media gateways. See [Details: Call Summary](https://www.twilio.com/docs/voice/voice-insights/api/call/details-call-summary#edges-and-their-properties) for the object properties. |
| `conversation_relay_data` | oneOf(`base_relay_data`, `tts_latency_relay_data`, `stt_latency_relay_data`, `interrupt_relay_data`, `last_token_received_relay_data`, `configurations_relay_data`, `language_changed_relay_data`, `call_wrap_up_relay_data`, `error_relay_data`) |  | Contains information about the Conversation Relay (CRelay) connection used in calls. |

## insights.v1.call.metric

| Field | Type | Required | Description |
|---|---|---|---|
| `timestamp` | string |  | Timestamp of metric sample. Samples are taken every 10 seconds and contain the metrics for the previous 10 seconds. |
| `call_sid` | string |  | The unique SID identifier of the Call. |
| `account_sid` | string |  | The unique SID identifier of the Account. |
| `edge` | `metric_enum_twilio_edge` |  | The Twilio media edge this Metric was captured on. One of `unknown_edge`, `carrier_edge`, `sip_edge`, `sdk_edge` or `client_edge`. |
| `direction` | `metric_enum_stream_direction` |  | The Direction of the media stream from the perspective of the Twilio media edge. One of `unknown`, `inbound`, `outbound` or `both`. |
| `carrier_edge` | object |  | Contains metrics and properties for the Twilio media gateway of a PSTN call. |
| `sip_edge` | object |  | Contains metrics and properties for the Twilio media gateway of a SIP Interface or Trunking call. |
| `sdk_edge` | object |  | Contains metrics and properties for the SDK sensor library for Client calls. |
| `client_edge` | object |  | Contains metrics and properties for the Twilio media gateway of a Client call. |

## insights.v1.call.summary

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique SID identifier of the Account. |
| `call_sid` | string |  | The unique SID identifier of the Call. |
| `call_type` | `summary_enum_call_type` |  | The Call Type of the summarized Call. One of `carrier`, `sip`, `trunking`, `client` and `whatsapp`. |
| `call_state` | `summary_enum_call_state` |  | The Call State of the summarized Call. One of `ringing`, `completed`, `busy`, `fail`, `noanswer`, `canceled`, `answered`, `undialed`. |
| `answered_by` | `summary_enum_answered_by` |  | The Answered By value for the summarized call based on `Answering Machine Detection (AMD)`. One of `unknown`, `machine_start`, `machine_end_beep`, `machine_end_silence`, `machine_end_other`, `human` or `fax`. Refer to [AMD](https://www.twilio.com/docs/voice/answering-machine-detection) for more detail. |
| `processing_state` | `summary_enum_processing_state` |  | The Processing State of the Call Summary. The Processing State will be `partial` until the assembly of the Call Summary finishes, which occurs approximately 30 minutes after Call end. Then the Processing State changes to `complete` |
| `created_time` | string (date-time) |  | The time at which the Call was created, given in ISO 8601 format. Can be different from `start_time` in the event of queueing due to CPS |
| `start_time` | string (date-time) |  | The time at which the Call was started, given in ISO 8601 format. |
| `end_time` | string (date-time) |  | The time at which the Call was ended, given in ISO 8601 format. |
| `duration` | integer |  | Duration between when the call was initiated and the call was ended |
| `connect_duration` | integer |  | Duration between when the call was answered and when it ended |
| `from` | object |  | `object` The calling party. See [Details: Call Summary](https://www.twilio.com/docs/voice/voice-insights/api/call/details-call-summary#tofrom-object) for the object properties. |
| `to` | object |  | `object` The called party. See [Details: Call Summary](https://www.twilio.com/docs/voice/voice-insights/api/call/details-call-summary#tofrom-object) for the object properties. |
| `carrier_edge` | object |  | `object` Contains metrics and properties for the Twilio media gateway of a PSTN call. See [Details: Call Summary](https://www.twilio.com/docs/voice/voice-insights/api/call/details-call-summary#edges-and-their-properties) for the object properties. |
| `client_edge` | object |  | `object` Contains metrics and properties for the Twilio media gateway of a Client call. See [Details: Call Summary](https://www.twilio.com/docs/voice/voice-insights/api/call/details-call-summary#edges-and-their-properties) for the object properties. |
| `sdk_edge` | object |  | `object` Contains metrics and properties for the SDK sensor library for Client calls. See [Details: Call Summary](https://www.twilio.com/docs/voice/voice-insights/api/call/details-call-summary#edges-and-their-properties) for the object properties. |
| `sip_edge` | object |  | `object` Contains metrics and properties for the Twilio media gateway of a SIP Interface or Trunking call. See [Details: Call Summary](https://www.twilio.com/docs/voice/voice-insights/api/call/details-call-summary#edges-and-their-properties) for the object properties. |
| `tags` | array of string |  | [Tags](https://www.twilio.com/docs/voice/voice-insights/api/call/details-call-tags) that Voice Insights analysis applies to calls. They indicate a condition that may influence the subjective experience of call audio quality. |
| `url` | string (uri) |  | The URL of this resource. |
| `attributes` | object |  | `object` Attributes capturing call-flow-specific details. See [Details: Call Summary](https://www.twilio.com/docs/voice/voice-insights/api/call/details-call-summary#attributes-object) for the object properties. |
| `properties` | object |  | `object` Contains edge-agnostic call-level details. See [Details: Call Summary](https://www.twilio.com/docs/voice/voice-insights/api/call/details-call-summary#properties-object) for the object properties. |
| `trust` | object |  | `object` Contains trusted communications details including Branded Call and verified caller ID. See [Details: Call Summary](https://www.twilio.com/docs/voice/voice-insights/api/call/details-call-summary#trust-object) for the object properties. |
| `annotation` | object |  | `object` Programmatically labeled annotations for the Call. Developers can update the Call Summary records with Annotation during or after a Call. Annotations can be updated as long as the Call Summary record is addressable via the API. See [Details: Call Summary](https://www.twilio.com/docs/voice/voice-insights/api/call/details-call-summary#annotation-object) for the object properties. |
| `agent_session_summaries` | array of `call_summary_agent_session_summary` |  | `object` List of session summaries for conversation relay. See [Details: Call Summary](https://www.twilio.com/docs/voice/voice-insights/api/call/details-call-summary#conversation-relay-object) for the object properties. |

## insights.v1.call_stats

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | Account SID the stats belong to |
| `window` | `insights.v1.call_stats.window` |  | Overall time window covering all buckets |
| `stats` | array of `insights.v1.call_stats.stats_bucket` |  | One StatsBucket per interval within the requested window |

## insights.v1.call_stats.metrics

Numeric aggregate with avg/max/min, rounded to 2 decimal places

| Field | Type | Required | Description |
|---|---|---|---|
| `avg` | number (double) |  |  |
| `max` | number (double) |  |  |
| `min` | number (double) |  |  |

## insights.v1.call_stats.stats_bucket

| Field | Type | Required | Description |
|---|---|---|---|
| `window` | `insights.v1.call_stats.window` |  |  |
| `calls` | object |  | Call counts keyed by call direction/kind (dynamic keys) |
| `pdd` | `insights.v1.call_stats.metrics` |  | Post-dial delay in seconds |
| `duration` | `insights.v1.call_stats.metrics` |  | Call duration in seconds |
| `call_states` | object |  | Count of calls per call state |
| `direction` | object |  | Count of calls per direction |
| `disconnected` | object |  | Count of calls by who disconnected (caller / callee / unknown) |
| `last_sip_response` | object |  | Count of calls by last SIP response code |
| `callee_country` | object |  | Count of calls by callee country code |
| `caller_country` | object |  | Count of calls by caller country code |
| `insight_tags` | object |  | Count of calls per insight tag |
| `sdk_tags` | object |  | Count of calls per SDK tag |
| `sli_tags` | object |  | Count of calls per SLI error tag |
| `in_conference` | object |  | Count of calls split by whether they were in a conference |
| `call_direction` | object |  | Count of calls per call direction |

## insights.v1.call_stats.window

| Field | Type | Required | Description |
|---|---|---|---|
| `start` | string (date-time) |  | Bucket start time (ISO 8601) |
| `start_millis` | integer (int64) |  | Bucket start time as epoch milliseconds |
| `end` | string (date-time) |  | Bucket end time (ISO 8601) |
| `end_millis` | integer (int64) |  | Bucket end time as epoch milliseconds |
| `interval` | string |  | Bucket interval (e.g. "1h") |

## insights.v1.call_summaries

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique SID identifier of the Account. |
| `call_sid` | string |  | The unique SID identifier of the Call. |
| `answered_by` | `call_summaries_enum_answered_by` |  | The Answered By value for the summarized call based on `Answering Machine Detection (AMD)`. One of `unknown`, `machine_start`, `machine_end_beep`, `machine_end_silence`, `machine_end_other`, `human` or `fax`. Refer to [AMD](https://www.twilio.com/docs/voice/answering-machine-detection) for more detail. |
| `call_type` | `call_summaries_enum_call_type` |  | The Call Type of the summarized Call. One of `carrier`, `sip`, `trunking` or `client`. |
| `call_state` | `call_summaries_enum_call_state` |  | The Call State of the summarized Call. One of `ringing`, `completed`, `busy`, `fail`, `noanswer`, `canceled`, `answered`, `undialed`. |
| `processing_state` | `call_summaries_enum_processing_state` |  | The Processing State of the Call Summary. The Processing State will be `partial` until the assembly of the Call Summary finishes, which occurs approximately 30 minutes after Call end. Then the Processing State changes to `complete` |
| `created_time` | string (date-time) |  | The time at which the Call was created, given in ISO 8601 format. Can be different from `start_time` in the event of queueing due to CPS |
| `start_time` | string (date-time) |  | The time at which the Call was started, given in ISO 8601 format. |
| `end_time` | string (date-time) |  | The time at which the Call was ended, given in ISO 8601 format. |
| `duration` | integer |  | Duration between when the call was initiated and the call was ended |
| `connect_duration` | integer |  | Duration between when the call was answered and when it ended |
| `from` | object |  | `object` The calling party. See [Details: Call Summary](https://www.twilio.com/docs/voice/voice-insights/api/call/details-call-summary#tofrom-object) for the object properties. |
| `to` | object |  | `object` The called party. See [Details: Call Summary](https://www.twilio.com/docs/voice/voice-insights/api/call/details-call-summary#tofrom-object) for the object properties. |
| `carrier_edge` | object |  | `object` Contains metrics and properties for the Twilio media gateway of a PSTN call. See [Details: Call Summary](https://www.twilio.com/docs/voice/voice-insights/api/call/details-call-summary#edges-and-their-properties) for the object properties. |
| `client_edge` | object |  | `object` Contains metrics and properties for the Twilio media gateway of a Client call. See [Details: Call Summary](https://www.twilio.com/docs/voice/voice-insights/api/call/details-call-summary#edges-and-their-properties) for the object properties. |
| `sdk_edge` | object |  | `object` Contains metrics and properties for the SDK sensor library for Client calls. See [Details: Call Summary](https://www.twilio.com/docs/voice/voice-insights/api/call/details-call-summary#edges-and-their-properties) for the object properties. |
| `sip_edge` | object |  | `object` Contains metrics and properties for the Twilio media gateway of a SIP Interface or Trunking call. See [Details: Call Summary](https://www.twilio.com/docs/voice/voice-insights/api/call/details-call-summary#edges-and-their-properties) for the object properties. |
| `tags` | array of string |  | [Tags](https://www.twilio.com/docs/voice/voice-insights/api/call/details-call-tags) that Voice Insights analysis applies to calls. They indicate a condition that may influence the subjective experience of call audio quality. |
| `url` | string (uri) |  | The URL of this resource. |
| `attributes` | object |  | `object` Attributes capturing call-flow-specific details. See [Details: Call Summary](https://www.twilio.com/docs/voice/voice-insights/api/call/details-call-summary#attributes-object) for the object properties. |
| `properties` | object |  | `object` Contains edge-agnostic call-level details. See [Details: Call Summary](https://www.twilio.com/docs/voice/voice-insights/api/call/details-call-summary#properties-object) for the object properties. |
| `trust` | object |  | `object` Contains trusted communications details including Branded Call and verified caller ID. See [Details: Call Summary](https://www.twilio.com/docs/voice/voice-insights/api/call/details-call-summary#trust-object) for the object properties. |
| `annotation` | object |  | `object` Programmatically labeled annotations for the Call. Developers can update the Call Summary records with Annotation during or after a Call. Annotations can be updated as long as the Call Summary record is addressable via the API. See [Details: Call Summary](https://www.twilio.com/docs/voice/voice-insights/api/call/details-call-summary#annotation-object) for the object properties. |
| `agent_session_summaries` | array of `call_summary_agent_session_summary` |  | `array[object]` List of agent session summaries for conversation relay. See [Details: Call Summary](https://www.twilio.com/docs/voice/voice-insights/api/call/details-call-summary#conversation-relay-object) for the object properties. |

## insights.v1.conference

| Field | Type | Required | Description |
|---|---|---|---|
| `conference_sid` | string |  | The unique SID identifier of the Conference. |
| `account_sid` | string |  | The unique SID identifier of the Account. |
| `friendly_name` | string |  | Custom label for the conference resource, up to 64 characters. |
| `create_time` | string (date-time) |  | Conference creation date and time in ISO 8601 format. |
| `start_time` | string (date-time) |  | Timestamp in ISO 8601 format when the conference started. Conferences do not start until at least two participants join, at least one of whom has startConferenceOnEnter=true. |
| `end_time` | string (date-time) |  | Conference end date and time in ISO 8601 format. |
| `duration_seconds` | integer |  | Conference duration in seconds. |
| `connect_duration_seconds` | integer |  | Duration of the between conference start event and conference end event in seconds. |
| `status` | `conference_enum_conference_status` |  | Status of this Conference; `in_progress`, `not_started`, `completed` or `summary_timeout`. if Twilio don't receive `last_participant_left` event, summary will be timeout after 24 hours |
| `max_participants` | integer |  | Maximum number of concurrent participants as specified by the configuration. |
| `max_concurrent_participants` | integer |  | Actual maximum number of concurrent participants in the conference. |
| `unique_participants` | integer |  | Unique conference participants based on caller ID. |
| `end_reason` | `conference_enum_conference_end_reason` |  | Conference end reason; e.g. last participant left, modified by API, etc. |
| `ended_by` | string |  | Call SID of the participant whose actions ended the conference. |
| `mixer_region` | `conference_enum_region` |  | Twilio region where the conference media was mixed. |
| `mixer_region_requested` | `conference_enum_region` |  | Twilio region where conference mixed was specified to be mixed in configuration. |
| `recording_enabled` | boolean |  | Boolean. Indicates whether recording was enabled at the conference mixer. |
| `detected_issues` | object |  | Potential issues detected by Twilio during the conference. |
| `tags` | array of `conference_enum_tag` |  | Tags for detected conference conditions and participant behaviors which may be of interest. |
| `tag_info` | object |  | Object. Contains details about conference tags including severity. |
| `processing_state` | `conference_enum_processing_state` |  | Processing state for the Conference Summary resource. Will be `in_progress` while data is being aggregated, `timeout` if Twilio couldn't process the summary in 24hrs, and `complete` once aggregations and analysis has ended. |
| `url` | string (uri) |  | The URL of this resource. |
| `links` | object (uri-map) |  | Contains a dictionary of URL links to nested resources of this Conference. |

## insights.v1.conference.conference_participant

| Field | Type | Required | Description |
|---|---|---|---|
| `participant_sid` | string |  | SID for this participant. |
| `label` | string |  | The user-specified label of this participant. |
| `conference_sid` | string |  | The unique SID identifier of the Conference. |
| `call_sid` | string |  | Unique SID identifier of the call that generated the Participant resource. |
| `account_sid` | string |  | The unique SID identifier of the Account. |
| `call_direction` | `conference_participant_enum_call_direction` |  | Call direction of the participant; inbound or outbound. |
| `from` | string |  | Caller ID of the calling party. |
| `to` | string |  | Called party. |
| `call_status` | `conference_participant_enum_call_status` |  | Call status of the call that generated the participant. |
| `country_code` | string |  | ISO alpha-2 country code of the participant based on caller ID or called number. |
| `is_moderator` | boolean |  | Boolean. Indicates whether participant had startConferenceOnEnter=true or endConferenceOnExit=true. |
| `join_time` | string (date-time) |  | ISO 8601 timestamp of participant join event. |
| `leave_time` | string (date-time) |  | ISO 8601 timestamp of participant leave event. |
| `duration_seconds` | integer |  | Participant durations in seconds. |
| `outbound_queue_length` | integer |  | Add Participant API only. Estimated time in queue at call creation. |
| `outbound_time_in_queue` | integer |  | Add Participant API only. Actual time in queue in seconds. |
| `jitter_buffer_size` | `conference_participant_enum_jitter_buffer_size` |  | The Jitter Buffer Size of this Conference Participant. One of `large`, `small`, `medium` or `off`. |
| `is_coach` | boolean |  | Boolean. Indicated whether participant was a coach. |
| `coached_participants` | array of string |  | Call SIDs coached by this participant. |
| `participant_region` | `conference_participant_enum_region` |  | Twilio region where the participant media originates. |
| `conference_region` | `conference_participant_enum_region` |  | The Conference Region of this Conference Participant. One of `us1`, `us2`, `au1`, `br1`, `ie1`, `jp1`, `sg1` or `de1`. |
| `call_type` | `conference_participant_enum_call_type` |  | The Call Type of this Conference Participant. One of `carrier`, `client` or `sip`. |
| `processing_state` | `conference_participant_enum_processing_state` |  | Processing state of the Participant Summary. Will be `in_progress` while data is being aggregated, `timeout` if Twilio couldn't process the summary in 24hrs, and `complete` once aggregations and analysis has ended. |
| `properties` | object |  | Participant properties and metadata. |
| `events` | object |  | Object containing information of actions taken by participants. Contains a dictionary of URL links to nested resources of this Conference Participant. |
| `metrics` | object |  | Object. Contains participant call quality metrics. |
| `url` | string (uri) |  | The URL of this resource. |

## insights.v1.video_room_summary

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | Account SID associated with this room. |
| `room_sid` | string |  | Unique identifier for the room. |
| `room_name` | string |  | Room friendly name. |
| `create_time` | string (date-time) |  | Creation time of the room. |
| `end_time` | string (date-time) |  | End time for the room. |
| `room_type` | `video_room_summary_enum_room_type` |  | Type of room. Can be `go`, `peer_to_peer`, `group`, or `group_small`. |
| `room_status` | `video_room_summary_enum_room_status` |  | Status of the room. Can be `in_progress` or `completed`. |
| `status_callback` | string (uri) |  | Webhook provided for status callbacks. |
| `status_callback_method` | string (http-method) enum: GET, POST |  | HTTP method provided for status callback URL. |
| `created_method` | `video_room_summary_enum_created_method` |  | How the room was created. Can be `sdk`, `ad_hoc`, or `api`. |
| `end_reason` | `video_room_summary_enum_end_reason` |  | Reason the room ended. Can be `room_ended_via_api` or `timeout`. |
| `max_participants` | integer |  | Max number of total participants allowed by the application settings. |
| `unique_participants` | integer |  | Number of participants. May include duplicate identities for participants who left and rejoined. |
| `unique_participant_identities` | integer |  | Unique number of participant identities. |
| `concurrent_participants` | integer |  | Actual number of concurrent participants. |
| `max_concurrent_participants` | integer |  | Maximum number of participants allowed in the room at the same time allowed by the application settings. |
| `codecs` | array of `video_room_summary_enum_codec` |  | Codecs used by participants in the room. Can be `VP8`, `H264`, or `VP9`. |
| `media_region` | `video_room_summary_enum_twilio_realm` |  | Region of Twilio media servers for the room. See [the list of possible media servers here](https://www.twilio.com/docs/video/ip-addresses). |
| `duration_sec` | integer (int64) |  | Total room duration from create time to end time. |
| `total_participant_duration_sec` | integer (int64) |  | Combined amount of participant time in the room. |
| `total_recording_duration_sec` | integer (int64) |  | Combined amount of recorded seconds for participants in the room. |
| `processing_state` | `video_room_summary_enum_processing_state` |  | Video Log Analyzer resource state. Will be either `in-progress` or `complete`. `in-progress` indicates that more details may be appended to the resource. `complete` indicates no further information will be added. |
| `recording_enabled` | boolean |  | Boolean indicating if recording is enabled for the room. |
| `edge_location` | `video_room_summary_enum_edge_location` |  | Edge location of Twilio media servers for the room. See [the list of public edge locations](https://www.twilio.com/docs/global-infrastructure/edge-locations#public-edge-locations) for the possible values. |
| `url` | string (uri) |  | URL for the room resource. |
| `links` | object (uri-map) |  | Room subresources. |

## insights.v1.video_room_summary.video_participant_summary

| Field | Type | Required | Description |
|---|---|---|---|
| `participant_sid` | string |  | Unique identifier for the participant. |
| `participant_identity` | string |  | The application-defined string that uniquely identifies the participant within a Room. |
| `join_time` | string (date-time) |  | When the participant joined the room. |
| `leave_time` | string (date-time) |  | When the participant left the room. |
| `duration_sec` | integer (int64) |  | Amount of time in seconds the participant was in the room. |
| `account_sid` | string |  | Account SID associated with the room. |
| `room_sid` | string |  | Unique identifier for the room. |
| `status` | `video_participant_summary_enum_room_status` |  | Status of the room. Can be `in_progress` or `completed`. |
| `codecs` | array of `video_participant_summary_enum_codec` |  | Codecs detected from the participant. Can be `VP8`, `H264`, or `VP9`. |
| `end_reason` | string |  | Reason the participant left the room. See [the list of possible values here](https://www.twilio.com/docs/video/troubleshooting/video-log-analyzer-api#end_reason). |
| `error_code` | integer |  | Errors encountered by the participant. |
| `error_code_url` | string |  | Twilio error code dictionary link. |
| `media_region` | `video_participant_summary_enum_twilio_realm` |  | Twilio media region the participant connected to. See [the list of possible media servers here](https://www.twilio.com/docs/video/ip-addresses). |
| `properties` | object |  | Object containing information about the participant's data from the room. See [below](https://www.twilio.com/docs/video/troubleshooting/video-log-analyzer-api#properties) for more information. |
| `edge_location` | `video_participant_summary_enum_edge_location` |  | Name of the edge location the participant connected to. See [the list of public edge locations](https://www.twilio.com/docs/global-infrastructure/edge-locations#public-edge-locations) for the possible values. |
| `publisher_info` | object |  | Object containing information about the SDK name and version. See [below](https://www.twilio.com/docs/video/troubleshooting/video-log-analyzer-api#publisher_info) for more information. |
| `url` | string (uri) |  | URL of the participant resource. |

## interrupt_event

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string enum: DTMF, SPEECH |  | Type of interruption event. |

## interrupt_relay_data

| Field | Type | Required | Description |
|---|---|---|---|
| `session_id` | string | yes | Session id of the conversation relay. |
| `sequence_number` | integer | yes | Sequence number of the event. |
| `interrupt` | `interrupt_event` | yes |  |

## language_changed_event

| Field | Type | Required | Description |
|---|---|---|---|
| `tts_language_code` | string |  |  |
| `transcription_language_code` | string |  |  |

## language_changed_relay_data

| Field | Type | Required | Description |
|---|---|---|---|
| `session_id` | string | yes | Session id of the conversation relay. |
| `sequence_number` | integer | yes | Sequence number of the event. |
| `language_changed` | `language_changed_event` | yes |  |

## last_token_received_event

| Field | Type | Required | Description |
|---|---|---|---|
| `total_tokens` | integer |  | Total number of tokens received. |
| `total_words` | integer |  | Total number of words received. |

## last_token_received_relay_data

| Field | Type | Required | Description |
|---|---|---|---|
| `session_id` | string | yes | Session id of the conversation relay. |
| `sequence_number` | integer | yes | Sequence number of the event. |
| `last_token_received` | `last_token_received_event` | yes |  |

## latency_event

| Field | Type | Required | Description |
|---|---|---|---|
| `latency_ms` | integer |  | Latency in milliseconds. |

## metric_enum_stream_direction

Type: string enum: unknown, inbound, outbound, both

## metric_enum_twilio_edge

Type: string enum: unknown_edge, carrier_edge, sip_edge, sdk_edge, client_edge

## stt_latency_relay_data

| Field | Type | Required | Description |
|---|---|---|---|
| `session_id` | string | yes | Session id of the conversation relay. |
| `sequence_number` | integer | yes | Sequence number of the event. |
| `stt_latency` | `latency_event` | yes |  |

## summary_enum_answered_by

Type: string enum: unknown, machine_start, machine_end_beep, machine_end_silence, machine_end_other, human, fax

## summary_enum_call_state

Type: string enum: ringing, completed, busy, fail, noanswer, canceled, answered, undialed

## summary_enum_call_type

Type: string enum: carrier, sip, trunking, client, whatsapp

## summary_enum_processing_state

Type: string enum: complete, partial

## tts_latency_relay_data

| Field | Type | Required | Description |
|---|---|---|---|
| `session_id` | string | yes | Session id of the conversation relay. |
| `sequence_number` | integer | yes | Sequence number of the event. |
| `tts_latency` | `latency_event` | yes |  |

## video_participant_summary_enum_codec

Type: string enum: VP8, H264, VP9, opus

## video_participant_summary_enum_edge_location

Type: string enum: ashburn, dublin, frankfurt, singapore, sydney, sao_paulo, roaming, umatilla, tokyo

## video_participant_summary_enum_room_status

Type: string enum: in_progress, connected, completed, disconnected

## video_participant_summary_enum_twilio_realm

Type: string enum: us1, us2, au1, br1, ie1, jp1, sg1, in1, de1, gll

## video_room_summary_enum_codec

Type: string enum: VP8, H264, VP9, opus

## video_room_summary_enum_created_method

Type: string enum: sdk, ad_hoc, api

## video_room_summary_enum_edge_location

Type: string enum: ashburn, dublin, frankfurt, singapore, sydney, sao_paulo, roaming, umatilla, tokyo

## video_room_summary_enum_end_reason

Type: string enum: room_ended_via_api, timeout

## video_room_summary_enum_processing_state

Type: string enum: complete, in_progress, timeout, not_started

## video_room_summary_enum_room_status

Type: string enum: in_progress, completed

## video_room_summary_enum_room_type

Type: string enum: go, peer_to_peer, group, group_small

## video_room_summary_enum_twilio_realm

Type: string enum: us1, us2, au1, br1, ie1, jp1, sg1, in1, de1, gll

