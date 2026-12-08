# Twilio - Lookups 1.0.0 — schemas

## CallForwardingInfo

| Field | Type | Required | Description |
|---|---|---|---|
| `call_forwarding_enabled` | boolean |  |  |
| `error_code` | integer (int32) |  |  |

## CallerNameInfo

| Field | Type | Required | Description |
|---|---|---|---|
| `caller_name` | string |  |  |
| `caller_type` | string |  |  |
| `error_code` | integer |  |  |

## IdentityMatchInfo

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name_match` | string |  |  |
| `last_name_match` | string |  |  |
| `address_lines_match` | string |  |  |
| `city_match` | string |  |  |
| `state_match` | string |  |  |
| `postal_code_match` | string |  |  |
| `address_country_match` | string |  |  |
| `national_id_match` | string |  |  |
| `date_of_birth_match` | string |  |  |
| `summary_score` | integer (int32) |  |  |
| `error_code` | integer (int32) |  |  |
| `error_message` | string |  |  |

## IdentityMatchParameters

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string |  |  |
| `last_name` | string |  |  |
| `address_line1` | string |  |  |
| `address_line2` | string |  |  |
| `city` | string |  |  |
| `state` | string |  |  |
| `postal_code` | string |  |  |
| `address_country_code` | string |  |  |
| `national_id` | string |  |  |
| `date_of_birth` | string |  |  |

## JobResult

| Field | Type | Required | Description |
|---|---|---|---|
| `file_url` | string (uri) |  |  |
| `total_count` | integer (int32) |  |  |
| `processed_count` | integer (int32) |  |  |
| `success_count` | integer (int32) |  |  |
| `error_count` | integer (int32) |  |  |
| `details` | string |  |  |
| `error_file_url` | string (uri) |  |  |
| `expires_at` | string (date-time) |  |  |

## JobStatus

Type: string enum: CREATED, FILE_RECEIVED, QUEUED, IN_PROGRESS, COMPLETED, FAILED, STOPPED, STOP_REQUESTED

## JobThresholds

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | number (float) |  |  |

## LastSimSwapInfo

| Field | Type | Required | Description |
|---|---|---|---|
| `last_sim_swap_date` | string (date-time) |  |  |
| `swapped_period` | string |  |  |
| `swapped_in_period` | boolean |  |  |

## LineStatusInfo

| Field | Type | Required | Description |
|---|---|---|---|
| `status` | string |  |  |
| `error_code` | integer |  |  |

## LineTypeIntelligenceInfo

| Field | Type | Required | Description |
|---|---|---|---|
| `mobile_country_code` | string |  |  |
| `mobile_network_code` | string |  |  |
| `carrier_name` | string |  |  |
| `type` | string |  |  |
| `error_code` | integer |  |  |

## LookupBatchRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `correlation_id` | string |  | Unique identifier used to match request with response |
| `phone_number` | string | yes |  |
| `fields` | array of string enum: caller_name, sim_swap, call_forwarding, line_type_intelligence, line_status, identity_match, reassigned_number, sms_pumping_risk |  |  |
| `country_code` | string |  |  |
| `identity_match` | `IdentityMatchParameters` |  |  |
| `reassigned_number` | `ReassignedNumberParameters` |  |  |
| `sms_pumping_risk` | `RiskParameters` |  |  |

## LookupBatchResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `correlation_id` | string |  | Unique identifier used to match request with response |
| `twilio_error_code` | integer |  | Twilio error code in case that the request to downstream fails |
| `calling_country_code` | string |  |  |
| `country_code` | string |  |  |
| `phone_number` | string |  |  |
| `national_format` | string |  |  |
| `valid` | boolean |  |  |
| `validation_errors` | array of string |  |  |
| `caller_name` | `CallerNameInfo` |  |  |
| `sim_swap` | `SimSwapInfo` |  |  |
| `call_forwarding` | `CallForwardingInfo` |  |  |
| `line_type_intelligence` | `LineTypeIntelligenceInfo` |  |  |
| `line_status` | `LineStatusInfo` |  |  |
| `identity_match` | `IdentityMatchInfo` |  |  |
| `reassigned_number` | `ReassignedNumberInfo` |  |  |
| `sms_pumping_risk` | `SmsPumpingRiskInfo` |  |  |
| `phone_number_quality_score` | object |  |  |
| `pre_fill` | object |  |  |

## LookupJobRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `friendly_name` | string |  |  |
| `description` | string |  |  |
| `thresholds` | `JobThresholds` |  |  |

## LookupJobResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `job_sid` | string |  |  |
| `friendly_name` | string |  |  |
| `description` | string |  |  |
| `status` | `JobStatus` |  |  |
| `thresholds` | `JobThresholds` |  |  |
| `created_at` | string (date-time) |  |  |
| `completed_at` | string (date-time) |  |  |
| `result` | `JobResult` |  |  |
| `twilio_error_code` | integer |  |  |

## LookupQueryRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `phone_number` | string | yes | The phone number to lookup in E.164 or national format. Default country code is +1 (North America). |
| `country_code` | string |  | The [country code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) used if the phone number provided is in national format. |
| `fields` | array of string enum: validation, caller_name, sim_swap, call_forwarding, line_status, line_type_intelligence, identity_match, reassigned_number, sms_pumping_risk |  | Packages of information to return for the phone number. Each package needs to be listed once. When no package is sent, only number validation is performed. |
| `identity_match` | `IdentityMatchParameters` |  |  |
| `reassigned_number` | `ReassignedNumberParameters` |  |  |
| `sms_pumping_risk` | `RiskParameters` |  |  |

## LookupQueryResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `calling_country_code` | string |  | International dialing prefix of the phone number defined in the E.164 standard. |
| `country_code` | string |  | The phone number's [ISO country code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2). |
| `phone_number` | string (phone-number) |  | The phone number in [E.164](https://www.twilio.com/docs/glossary/what-e164) format, which consists of a + followed by the country code and subscriber number. |
| `national_format` | string |  | The phone number in [national format](https://en.wikipedia.org/wiki/National_conventions_for_writing_telephone_numbers). |
| `valid` | boolean |  | Boolean which indicates if the phone number is in a valid range that can be freely assigned by a carrier to a user. |
| `validation_errors` | array of `ValidationError` |  | Contains reasons why a phone number is invalid. Possible values: TOO_SHORT, TOO_LONG, INVALID_BUT_POSSIBLE, INVALID_COUNTRY_CODE, INVALID_LENGTH, NOT_A_NUMBER. |
| `caller_name` | `CallerNameInfo` |  | An object that contains caller name information based on [CNAM](https://support.twilio.com/hc/en-us/articles/360051670533-Getting-Started-with-CNAM-Caller-ID). |
| `sim_swap` | `SimSwapInfo` |  | An object that contains information on the last date the subscriber identity module (SIM) was changed for a mobile phone number. |
| `call_forwarding` | `CallForwardingInfo` |  | An object that contains information on the unconditional call forwarding status of mobile phone number. |
| `line_type_intelligence` | `LineTypeIntelligenceInfo` |  | An object that contains line type information including the carrier name, mobile country code, and mobile network code. |
| `line_status` | `LineStatusInfo` |  | An object that contains line status information for a mobile phone number. |
| `identity_match` | `IdentityMatchInfo` |  | An object that contains identity match information. The result of comparing user-provided information including name, address, date of birth, national ID, against authoritative phone-based data sources |
| `reassigned_number` | `ReassignedNumberInfo` |  | An object that contains reassigned number information. Reassigned Numbers will return a phone number's reassignment status given a phone number and date |
| `sms_pumping_risk` | `SmsPumpingRiskInfo` |  | An object that contains information on if a phone number has been currently or previously blocked by Verify Fraud Guard for receiving malicious SMS pumping traffic as well as other signals associated with risky carriers and low conversion rates. |

## LookupResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `calling_country_code` | string |  | International dialing prefix of the phone number defined in the E.164 standard. |
| `country_code` | string |  | The phone number's [ISO country code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2). |
| `phone_number` | string (phone-number) |  | The phone number in [E.164](https://www.twilio.com/docs/glossary/what-e164) format, which consists of a + followed by the country code and subscriber number. |
| `national_format` | string |  | The phone number in [national format](https://en.wikipedia.org/wiki/National_conventions_for_writing_telephone_numbers). |
| `valid` | boolean |  | Boolean which indicates if the phone number is in a valid range that can be freely assigned by a carrier to a user. |
| `validation_errors` | array of `ValidationError` |  | Contains reasons why a phone number is invalid. Possible values: TOO_SHORT, TOO_LONG, INVALID_BUT_POSSIBLE, INVALID_COUNTRY_CODE, INVALID_LENGTH, NOT_A_NUMBER. |
| `caller_name` | `CallerNameInfo` |  | An object that contains caller name information based on [CNAM](https://support.twilio.com/hc/en-us/articles/360051670533-Getting-Started-with-CNAM-Caller-ID). |
| `sim_swap` | `SimSwapInfo` |  | An object that contains information on the last date the subscriber identity module (SIM) was changed for a mobile phone number. |
| `call_forwarding` | `CallForwardingInfo` |  | An object that contains information on the unconditional call forwarding status of mobile phone number. |
| `line_type_intelligence` | `LineTypeIntelligenceInfo` |  | An object that contains line type information including the carrier name, mobile country code, and mobile network code. |
| `line_status` | `LineStatusInfo` |  | An object that contains line status information for a mobile phone number. |
| `identity_match` | `IdentityMatchInfo` |  | An object that contains identity match information. The result of comparing user-provided information including name, address, date of birth, national ID, against authoritative phone-based data sources |
| `reassigned_number` | `ReassignedNumberInfo` |  | An object that contains reassigned number information. Reassigned Numbers will return a phone number's reassignment status given a phone number and date |
| `sms_pumping_risk` | `SmsPumpingRiskInfo` |  | An object that contains information on if a phone number has been currently or previously blocked by Verify Fraud Guard for receiving malicious SMS pumping traffic as well as other signals associated with risky carriers and low conversion rates. |
| `phone_number_quality_score` | object |  | An object that contains information of a mobile phone number quality score. Quality score will return a risk score about the phone number. |
| `pre_fill` | object |  | An object that contains pre fill information. pre_fill will return PII information associated with the phone number like first name, last name, address line, country code, state and postal code. |
| `url` | string (uri) |  | The absolute URL of the resource. |

## OverridesRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `line_type` | string enum: mobile, landline, tollFree, fixedVoip, nonFixedVoip, personal, premium, voicemail, sharedCost, uan, pager, unknown |  | The new line type to override the original line type |
| `reason` | string |  | The reason for the override |

## OverridesResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `phone_number` | string |  | The phone number for which the override was created |
| `original_line_type` | string enum: mobile, landline, tollFree, fixedVoip, nonFixedVoip, personal, premium, voicemail, sharedCost, uan, pager, unknown |  | The original line type |
| `overridden_line_type` | string enum: mobile, landline, tollFree, fixedVoip, nonFixedVoip, personal, premium, voicemail, sharedCost, uan, pager, unknown |  | The new line type after the override |
| `override_reason` | string |  | The reason for the override |
| `override_timestamp` | string (date-time) |  |  |
| `overridden_by_account_sid` | string |  | The Account SID for the user who made the override |

## RateLimitRequest

Rate limit request schema

| Field | Type | Required | Description |
|---|---|---|---|
| `limit` | integer (int32) |  | Limit of requests for the bucket |
| `ttl` | integer (int32) |  | Time to live of the rule |

## RateLimitResponse

Rate limit response schema

| Field | Type | Required | Description |
|---|---|---|---|
| `field` | string |  | Limit of requests for the bucket |
| `limit` | integer (int32) |  | Limit of requests for the bucket |
| `bucket` | string |  | Name of the bucket |
| `owner` | string |  | Owner of the rule |
| `ttl` | integer (int32) |  | Time to live of the rule |

## ReassignedNumberInfo

| Field | Type | Required | Description |
|---|---|---|---|
| `last_verified_date` | string |  |  |
| `is_number_reassigned` | string |  |  |
| `error_code` | string |  |  |

## ReassignedNumberParameters

| Field | Type | Required | Description |
|---|---|---|---|
| `last_verified_date` | string |  |  |

## RiskParameters

| Field | Type | Required | Description |
|---|---|---|---|
| `partner_sub_id` | string |  |  |

## SimSwapInfo

| Field | Type | Required | Description |
|---|---|---|---|
| `last_sim_swap` | `LastSimSwapInfo` |  |  |
| `carrier_name` | string |  |  |
| `mobile_country_code` | string |  |  |
| `mobile_network_code` | string |  |  |
| `error_code` | integer |  |  |

## SmsPumpingRiskInfo

| Field | Type | Required | Description |
|---|---|---|---|
| `carrier_risk_category` | string |  |  |
| `number_blocked` | boolean |  |  |
| `number_blocked_date` | string (date-time) |  |  |
| `number_blocked_last_3_months` | boolean |  |  |
| `sms_pumping_risk_score` | integer |  |  |
| `error_code` | integer |  |  |

## ValidationError

Contains reasons why a phone number is invalid. Possible values: TOO_SHORT, TOO_LONG, INVALID_BUT_POSSIBLE, INVALID_COUNTRY_CODE, INVALID_LENGTH, NOT_A_NUMBER.

Type: string enum: TOO_SHORT, TOO_LONG, INVALID_BUT_POSSIBLE, INVALID_COUNTRY_CODE, INVALID_LENGTH, NOT_A_NUMBER

