# Sample/reference Twilio API. 1.0.0 — schemas

## account_report

| Field | Type | Required | Description |
|---|---|---|---|
| `call_deliverability_score` | number (float) |  | The call deliverability score measures the network effectiveness in delivering calls by scoring calls reach the intended recipient. The score is a value between 0 and 100, where 100 indicates that all calls were successfully delivered. |
| `call_answer_score` | number (float) |  | The call answer score measures customers behavior to the delivered calls. The score is a value between 0 and 100, where 100 indicates that all calls were successfully answered. |
| `total_calls` | integer |  | Total number of calls made during the report period. |
| `call_direction` | object |  | Number of calls made in each direction. |
| `call_state` | object |  | Number of calls made in each state. |
| `call_type` | object |  | Number of calls made in each type. `carrier`, `sip`, `trunking`, `client`, `whatsapp` |
| `aloc` | number (float) |  | Average length of call in seconds. |
| `twilio_edge_location` | object |  | Number of calls made in each Twilio Edge location. Refer to [Public Edge Locations](https://www.twilio.com/docs/global-infrastructure/edge-locations#public-edge-locations) for more detail. |
| `caller_country_code` | object |  | Number of calls originating from each country (ISO alpha-2). |
| `callee_country_code` | object |  | Number of calls terminating in each country (ISO alpha-2). |
| `average_queue_time_ms` | number (float) |  | Average queue time in milliseconds. |
| `silent_calls_percentage` | number (float) |  | Percentage of silent calls. |
| `network_issues` | object |  | Network-quality indicators for SDK and Twilio Gateway traffic during the report period. |
| `KYT` | object |  | Know Your Traffic (KYT) metrics focused on outbound carrier performance and trust signals for the report period. |
| `answering_machine_detection` | object |  | Number of calls made in each answering machine detection. |

## branded_calling

Metrics related to Branded Calling bundled calls including CTIA for the report period.

| Field | Type | Required | Description |
|---|---|---|---|
| `total_branded_calls` | integer |  | Total number of Branded bundled calls. |
| `percent_branded_calls` | number (float) |  | Percentage of Branded bundled calls over total outbound calls. |
| `answer_rate` | number (float) |  | Answer rate for Branded bundled calls. |
| `human_answer_rate` | number (float) |  | Rate of Branded bundled calls that were answered by Human. |
| `engagement_rate` | number (float) |  | Engagement Rate for Branded bundled calls where its call length is longer than 60 seconds. |
| `by_use_case` | array of `branded_use_case_detail` |  | Details of branded calls by use case. |

## branded_use_case_detail

Associated metrics for Branded calls grouped by each use case.

| Field | Type | Required | Description |
|---|---|---|---|
| `use_case` | string |  | The name of supported use case for Branded calls. |
| `enabled_phonenumbers` | integer |  | The number of phone numbers enabled Branded calls. |
| `total_calls` | integer |  | The number of total outbound calls for the use case. |
| `answer_rate` | number (float) |  | Answer rate per each use case for Branded bundled calls. |
| `human_answer_rate` | number (float) |  | Rate of Branded bundled calls that were answered by Human per each use case for Branded bundled calls. |
| `engagement_rate` | number (float) |  | Engagement Rate for Branded bundled calls where its call length is longer than 60 seconds per each use case for Branded bundled calls. |

## county_carrier_value

| Field | Type | Required | Description |
|---|---|---|---|
| `country` | string |  |  |
| `carriers` | array of object |  |  |

## insights.v2.account_report

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique SID identifier of the Account. |
| `report_id` | string |  | The account level report identifier as Voice Insights Report TTID. |
| `status` | `report_status` |  |  |
| `request_meta` | `report_metadata` |  |  |
| `report` | `account_report` |  |  |
| `url` | string (uri) |  | The URL of this resource. |

## insights.v2.create_account_report_request

| Field | Type | Required | Description |
|---|---|---|---|
| `time_range` | object |  | Optional start and end date time for the report window. Defaults to the most recent 7 days when omitted. |
| `filters` | array of `report_filter` |  |  |

## insights.v2.create_phone_numbers_report_request

| Field | Type | Required | Description |
|---|---|---|---|
| `time_range` | object |  |  |
| `filters` | array of `phone_number_report_filter` |  |  |
| `size` | integer |  | The number of max available top Phone Numbers to generate. |

## insights.v2.create_report_response

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique SID identifier of the Account. |
| `report_id` | string |  | The report identifier as Voice Insights Report TTID. |
| `status` | `report_status` |  |  |
| `request_meta` | `report_metadata` |  |  |
| `url` | string (uri) |  | The URL of this resource. |

## insights.v2.inbound_phone_number_report

| Field | Type | Required | Description |
|---|---|---|---|
| `handle` | string |  | Inbound phone number handle represented in the report. |
| `total_calls` | integer |  | Total number of calls made with the given handle during the report period. |
| `call_answer_score` | number (float) |  | The call answer score measures customers behavior to the delivered calls. The score is a value between 0 and 100, where 100 indicates that all calls were successfully answered. |
| `call_state_percentage` | object |  | Percentage of calls made in each state. |
| `silent_calls_percentage` | number (float) |  | Percentage of inbound calls with silence tags over total outbound calls. A silent tag is indicative of a connectivity issue or muted audio. |

## insights.v2.outbound_phone_number_report

| Field | Type | Required | Description |
|---|---|---|---|
| `handle` | string |  | The outbound phone number handle. |
| `total_calls` | integer |  | Total number of outbound calls made with the given handle during the report period. |
| `call_answer_score` | number (float) |  | The call answer score measures customers behavior to the delivered calls. The score is a value between 0 and 100, where 100 indicates that all calls were successfully answered. |
| `calls_by_device_type` | object |  | Number of calls made with each device type. `voip`, `mobile`, `landline`, `unknown` |
| `answer_rate_device_type` | object |  | Answer rate for each device type. `voip`, `mobile`, `landline`, `unknown` |
| `call_state_percentage` | object |  | Percentage of calls made in each state. |
| `blocked_calls_by_carrier` | array of `county_carrier_value` |  | Percentage of blocked calls by carrier per country. |
| `silent_calls_percentage` | number (float) |  | Percentage of calls with silence tags over total calls. A silent tag is indicative of a connectivity issue or muted audio. |
| `short_duration_calls_percentage` | number (float) |  | Percentage of completed outbound calls under 10 seconds (PSTN Short call tags); More than 15% is typically low trust measured. |
| `long_duration_calls_percentage` | number (float) |  | Percentage of long duration calls ( >= 60 seconds) |
| `potential_robocalls_percentage` | number (float) |  | Percentage of completed outbound calls to unassigned or unallocated phone numbers. |
| `answering_machine_detection` | object |  | Number of calls made in answering machine detection (AMD) enabled. |

## phone_number_report_filter

| Field | Type | Required | Description |
|---|---|---|---|
| `key` | string |  | The name of the filter |
| `values` | array of string |  | List of supported filter values for the field name |

## report_filter

| Field | Type | Required | Description |
|---|---|---|---|
| `key` | string |  | The name of the filter 'call_state', 'call_direction', 'call_type', 'twilio_regions', 'caller_country_code', 'callee_country_code', 'silent' |
| `values` | array of string |  | List of supported filter values for the field name |

## report_metadata

| Field | Type | Required | Description |
|---|---|---|---|
| `start_datetime` | string (date-time) |  | Start date time of the report |
| `end_datetime` | string (date-time) |  | End date time of the report |
| `filters` | array of `report_filter` |  | Filter values applied to the report |

## report_status

The status of the report.

Type: string enum: created, running, completed

## stir_shaken

Metrics related to STIR/SHAKEN attestation A, B, and C for the report period.

| Field | Type | Required | Description |
|---|---|---|---|
| `call_count` | object |  | Total number of calls for each STIR/SHAKEN attestation category. |
| `percentage` | object |  | Percentage of calls for each STIR/SHAKEN attestation category. |
| `answer_rate` | object |  | Answer rate for each STIR/SHAKEN attestation category. |

## voice_integrity

Metrics related to Voice Integrity enabled calls for the report period.

| Field | Type | Required | Description |
|---|---|---|---|
| `enabled_calls` | integer |  | Total number of calls with Voice Integrity enabled. |
| `enabled_percentage` | number (float) |  | Percentage of calls with Voice Integrity enabled. |
| `calls_per_bundle` | array of `voice_integrity_calls_per_bundle` |  | Number of calls per Voice Integrity enabled Bundle Sid. |

## voice_integrity_calls_per_bundle

| Field | Type | Required | Description |
|---|---|---|---|
| `bundle_sid` | string |  | Voice Integrity Approved Profile Sid. |
| `enabled_phonenumbers` | integer |  | The number of Voice Integrity enabled and registered phone numbers per Bundle Sid. |
| `total_calls` | integer |  | The number of outbound calls on Voice Integrity enabled and registered number per Bundle Sid. |
| `answer_rate` | number (float) |  | Answer rate for calls on Voice Integrity enabled and registered number per Bundle Sid. |
| `human_answer_rate` | number (float) |  | Rate for calls on Voice Integrity enabled and registered number per Bundle Sid that were answered by Human per each use case for Branded bundled calls. |

