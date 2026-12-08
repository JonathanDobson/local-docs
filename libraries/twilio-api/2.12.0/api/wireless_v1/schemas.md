# Twilio - Wireless 1.0.0 — schemas

## account_usage_record_enum_granularity

How to summarize the usage by time. Can be: `daily`, `hourly`, or `all`. A value of `all` returns one Usage Record that describes the usage for the entire period.

Type: string enum: hourly, daily, all

## command_enum_command_mode

The mode used to send the SMS message. Can be: `text` or `binary`. The default SMS mode is `text`.

Type: string enum: text, binary

## command_enum_direction

The direction of the Command. Can be `to_sim` or `from_sim`. The value of `to_sim` is synonymous with the term `mobile terminated`, and `from_sim` is synonymous with the term `mobile originated`.

Type: string enum: from_sim, to_sim

## command_enum_status

The status of the Command. Can be: `queued`, `sent`, `delivered`, `received`, or `failed`. See [Status Values](https://www.twilio.com/docs/iot/wireless/api/command-resource#status-values) for a description of each state.

Type: string enum: queued, sent, delivered, received, failed

## command_enum_transport

The type of transport used. Can be: `sms` or `ip`.

Type: string enum: sms, ip

## rate_plan_enum_data_limit_strategy

The way the home network (T-Mobile USA) will behave after a SIM's usage exceeds its `data_limit`. Can be either `block` or `throttle`. Default is `block`.

Type: string enum: block, throttle

## sim_enum_reset_status

The connectivity reset status of the SIM. Can be: null or `resetting`. When a connectivity reset is initiated on a SIM, this property is `resetting`. After the reset completes, it is null.

Type: string enum: resetting

## sim_enum_status

The status of the Sim resource. Can be: `new`, `ready`, `active`, `deactivated`, `canceled`, `deleted`, `scheduled`, or `updating`. See [Status Values](https://www.twilio.com/docs/iot/wireless/api/sim-resource#status-values) for the description of each status.

Type: string enum: new, ready, active, suspended, deactivated, canceled, scheduled, updating

## usage_record_enum_granularity

How to summarize the usage by time. Can be: `daily`, `hourly`, or `all`. The default is `all`. A value of `all` returns one Usage Record that describes the usage for the entire period.

Type: string enum: hourly, daily, all

## wireless.v1.account_usage_record

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the AccountUsageRecord resource. |
| `period` | object |  | The time period for which usage is reported. Contains `start` and `end` properties that describe the period using GMT date-time values specified in [ISO 8601](https://www.iso.org/iso-8601-date-and-time-format.html) format. |
| `commands` | object |  | An object that describes the aggregated Commands usage for all SIMs during the specified period. See [Commands Usage Object](https://www.twilio.com/docs/iot/wireless/api/account-usagerecord-resource#commands-usage-object). |
| `data` | object |  | An object that describes the aggregated Data usage for all SIMs over the period. See [Data Usage Object](https://www.twilio.com/docs/iot/wireless/api/account-usagerecord-resource#data-usage-object). |

## wireless.v1.command

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Command resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Command resource. |
| `sim_sid` | string |  | The SID of the [Sim resource](https://www.twilio.com/docs/iot/wireless/api/sim-resource) that the Command was sent to or from. |
| `command` | string |  | The message being sent to or from the SIM. For text mode messages, this can be up to 160 characters. For binary mode messages, this is a series of up to 140 bytes of data encoded using base64. |
| `command_mode` | `command_enum_command_mode` |  |  |
| `transport` | `command_enum_transport` |  |  |
| `delivery_receipt_requested` | boolean |  | Whether to request a delivery receipt. |
| `status` | `command_enum_status` |  |  |
| `direction` | `command_enum_direction` |  |  |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://www.iso.org/iso-8601-date-and-time-format.html) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://www.iso.org/iso-8601-date-and-time-format.html) format. |
| `url` | string (uri) |  | The absolute URL of the resource. |

## wireless.v1.rate_plan

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the RatePlan resource. |
| `unique_name` | string |  | An application-defined string that uniquely identifies the resource. It can be used in place of the resource's `sid` in the URL to address the resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the RatePlan resource. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `data_enabled` | boolean |  | Whether SIMs can use GPRS/3G/4G/LTE data connectivity. |
| `data_metering` | string |  | The model used to meter data usage. Can be: `payg` and `quota-1`, `quota-10`, and `quota-50`. Learn more about the available [data metering models](https://www.twilio.com/docs/iot/wireless/api/rateplan-resource#payg-vs-quota-data-plans). |
| `data_limit` | integer |  | The total data usage (download and upload combined) in Megabytes that the Network allows during one month on the home network (T-Mobile USA). The metering period begins the day of activation and ends on the same day in the following month. Can be up to 2TB. |
| `messaging_enabled` | boolean |  | Whether SIMs can make, send, and receive SMS using [Commands](https://www.twilio.com/docs/iot/wireless/api/command-resource). |
| `voice_enabled` | boolean |  | Deprecated. Whether SIMs can make and receive voice calls. |
| `national_roaming_enabled` | boolean |  | Whether SIMs can roam on networks other than the home network (T-Mobile USA) in the United States. See [national roaming](https://www.twilio.com/docs/iot/wireless/api/rateplan-resource#national-roaming). |
| `national_roaming_data_limit` | integer |  | The total data usage (download and upload combined) in Megabytes that the Network allows during one month on non-home networks in the United States. The metering period begins the day of activation and ends on the same day in the following month. Can be up to 2TB. |
| `international_roaming` | array of string |  | The list of services that SIMs capable of using GPRS/3G/4G/LTE data connectivity can use outside of the United States. Can contain: `data` and `messaging`. |
| `international_roaming_data_limit` | integer |  | The total data usage (download and upload combined) in Megabytes that the Network allows during one month when roaming outside the United States. Can be up to 2TB. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://www.iso.org/iso-8601-date-and-time-format.html) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://www.iso.org/iso-8601-date-and-time-format.html) format. |
| `url` | string (uri) |  | The absolute URL of the resource. |

## wireless.v1.sim

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Sim resource. |
| `unique_name` | string |  | An application-defined string that uniquely identifies the resource. It can be used in place of the resource's `sid` in the URL to address the resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) to which the Sim resource belongs. |
| `rate_plan_sid` | string |  | The SID of the [RatePlan resource](https://www.twilio.com/docs/iot/wireless/api/rateplan-resource) to which the Sim resource is assigned. |
| `friendly_name` | string |  | The string that you assigned to describe the Sim resource. |
| `iccid` | string |  | The [ICCID](https://en.wikipedia.org/wiki/SIM_card#ICCID) associated with the SIM. |
| `e_id` | string |  | Deprecated. |
| `status` | `sim_enum_status` |  |  |
| `reset_status` | `sim_enum_reset_status` |  |  |
| `commands_callback_url` | string (uri) |  | The URL we call using the `commands_callback_method` when the SIM originates a machine-to-machine [Command](https://www.twilio.com/docs/iot/wireless/api/command-resource). Your server should respond with an HTTP status code in the 200 range; any response body will be ignored. |
| `commands_callback_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `commands_callback_url`. Can be: `POST` or `GET`. Default is `POST`. |
| `sms_fallback_method` | string (http-method) enum: GET, POST |  | Deprecated. |
| `sms_fallback_url` | string (uri) |  | Deprecated. |
| `sms_method` | string (http-method) enum: GET, POST |  | Deprecated. |
| `sms_url` | string (uri) |  | Deprecated. |
| `voice_fallback_method` | string (http-method) enum: GET, POST |  | Deprecated. The HTTP method we use to call `voice_fallback_url`. Can be: `GET` or `POST`. Default is `POST`. |
| `voice_fallback_url` | string (uri) |  | Deprecated. The URL we call using the `voice_fallback_method` when an error occurs while retrieving or executing the TwiML requested from `voice_url`. |
| `voice_method` | string (http-method) enum: GET, POST |  | Deprecated. The HTTP method we use to call `voice_url`. Can be: `GET` or `POST`. Default is `POST`. |
| `voice_url` | string (uri) |  | Deprecated. The URL we call using the `voice_method` when the SIM-connected device makes a voice call. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://www.iso.org/iso-8601-date-and-time-format.html) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the Sim resource was last updated specified in [ISO 8601](https://www.iso.org/iso-8601-date-and-time-format.html) format. |
| `url` | string (uri) |  | The absolute URL of the resource. |
| `links` | object (uri-map) |  | The URLs of related subresources. |
| `ip_address` | string |  | Deprecated. |

## wireless.v1.sim.data_session

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the DataSession resource. |
| `sim_sid` | string |  | The SID of the [Sim resource](https://www.twilio.com/docs/iot/wireless/api/sim-resource) that the Data Session is for. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the DataSession resource. |
| `radio_link` | string |  | The generation of wireless technology that the device was using. |
| `operator_mcc` | string |  | The 'mobile country code' is the unique ID of the home country where the Data Session took place. See: [MCC/MNC lookup](http://mcc-mnc.com/). |
| `operator_mnc` | string |  | The 'mobile network code' is the unique ID specific to the mobile operator network where the Data Session took place. |
| `operator_country` | string |  | The three letter country code representing where the device's Data Session took place. This is determined by looking up the `operator_mcc`. |
| `operator_name` | string |  | The friendly name of the mobile operator network that the [SIM](https://www.twilio.com/docs/iot/wireless/api/sim-resource)-connected device is attached to. This is determined by looking up the `operator_mnc`. |
| `cell_id` | string |  | The unique ID of the cellular tower that the device was attached to at the moment when the Data Session was last updated. |
| `cell_location_estimate` | object |  | An object that describes the estimated location in latitude and longitude where the device's Data Session took place. The location is derived from the `cell_id` when the Data Session was last updated. See [Cell Location Estimate Object](https://www.twilio.com/docs/iot/wireless/api/datasession-resource#cell-location-estimate-object). |
| `packets_uploaded` | integer |  | The number of packets uploaded by the device between the `start` time and when the Data Session was last updated. |
| `packets_downloaded` | integer |  | The number of packets downloaded by the device between the `start` time and when the Data Session was last updated. |
| `last_updated` | string (date-time) |  | The date that the resource was last updated, given as GMT in [ISO 8601](https://www.iso.org/iso-8601-date-and-time-format.html) format. |
| `start` | string (date-time) |  | The date that the Data Session started, given as GMT in [ISO 8601](https://www.iso.org/iso-8601-date-and-time-format.html) format. |
| `end` | string (date-time) |  | The date that the record ended, given as GMT in [ISO 8601](https://www.iso.org/iso-8601-date-and-time-format.html) format. |
| `imei` | string |  | The 'international mobile equipment identity' is the unique ID of the device using the SIM to connect. An IMEI is a 15-digit string: 14 digits for the device identifier plus a check digit calculated using the Luhn formula. |

## wireless.v1.sim.usage_record

| Field | Type | Required | Description |
|---|---|---|---|
| `sim_sid` | string |  | The SID of the [Sim resource](https://www.twilio.com/docs/iot/wireless/api/sim-resource) that this Usage Record is for. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the UsageRecord resource. |
| `period` | object |  | The time period for which the usage is reported. Contains `start` and `end` datetime values given as GMT in [ISO 8601](https://www.iso.org/iso-8601-date-and-time-format.html) format. |
| `commands` | object |  | An object that describes the SIM's usage of Commands during the specified period. See [Commands Usage Object](https://www.twilio.com/docs/iot/wireless/api/sim-usagerecord-resource#commands-usage-object). |
| `data` | object |  | An object that describes the SIM's data usage during the specified period. See [Data Usage Object](https://www.twilio.com/docs/iot/wireless/api/sim-usagerecord-resource#data-usage-object). |

