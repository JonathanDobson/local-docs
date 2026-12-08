# Twilio - Supersim 1.0.0 — schemas

## billing_period_enum_bp_type

The type of Billing Period. Can be `ready` or `active`.

Type: string enum: ready, active

## esim_profile_enum_status

The status of the eSIM Profile. Can be: `new`, `reserving`, `available`, `downloaded`, `installed` or `failed`. See the [eSIM Profile Status Values](https://www.twilio.com/docs/iot/supersim/api/esimprofile-resource#status-values) for a description of each.

Type: string enum: new, reserving, available, downloaded, installed, failed

## fleet_enum_data_metering

The model by which a SIMs usage is metered and billed. Defaults to `payg`.

Type: string enum: payg

## ip_command_enum_direction

Either `to_sim` or `from_sim`. Indicates whether the IP Command resource was sent from or to the Super SIM.

Type: string enum: to_sim, from_sim

## ip_command_enum_payload_type

Either “text” or “binary”. For an IP Command sent to a Super SIM, `payload_type` is configurable. For an IP Command sent from a Super SIM, `payload_type` is always “binary”.

Type: string enum: text, binary

## ip_command_enum_status

The delivery status of the IP Command. This is one of the following: “queued”, “sent”, “failed” or “received”.

Type: string enum: queued, sent, received, failed

## settings_update_enum_status

The Status of this Settings Update. One of `scheduled`, `in-progress`, `successful` or `failed`.

Type: string enum: scheduled, in-progress, successful, failed

## sim_enum_status

The status of the Super SIM. Can be `new`, `ready`, `active`, `inactive`, or `scheduled`. See the [Super SIM Status Values](https://www.twilio.com/docs/iot/supersim/api/sim-resource#status-values) for a description of each.

Type: string enum: new, ready, active, inactive, scheduled

## sim_enum_status_update

Type: string enum: ready, active, inactive

## sim_ip_address_enum_ip_address_version

IP address version of the corresponding IP address

Type: string enum: IPv4, IPv6

## sms_command_enum_direction

The direction of the SMS Command. Can be `to_sim` or `from_sim`. The value of `to_sim` is synonymous with the term `mobile terminated`, and `from_sim` is synonymous with the term `mobile originated`.

Type: string enum: to_sim, from_sim

## sms_command_enum_status

The status of the SMS Command. Can be: `queued`, `sent`, `delivered`, `received` or `failed`. See the [SMS Command Status Values](https://www.twilio.com/docs/iot/supersim/api/smscommand-resource#status-values) for a description of each.

Type: string enum: queued, sent, delivered, received, failed

## supersim.v1.esim_profile

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the eSIM Profile resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) to which the eSIM Profile resource belongs. |
| `iccid` | string |  | The [ICCID](https://en.wikipedia.org/wiki/Subscriber_identity_module#ICCID) associated with the Sim resource. |
| `sim_sid` | string |  | The SID of the [Sim](https://www.twilio.com/docs/iot/supersim/api/sim-resource) resource that this eSIM Profile controls. |
| `status` | `esim_profile_enum_status` |  |  |
| `eid` | string |  | Identifier of the eUICC that can claim the eSIM Profile. |
| `smdp_plus_address` | string (uri) |  | Address of the SM-DP+ server from which the Profile will be downloaded. The URL will appear once the eSIM Profile reaches the status `available`. |
| `matching_id` | string |  | Unique identifier of the eSIM profile that can be used to identify and download the eSIM profile from the SM-DP+ server. Populated if `generate_matching_id` is set to `true` when creating the eSIM profile reservation. |
| `activation_code` | string |  | Combined machine-readable activation code for acquiring an eSIM Profile with the Activation Code download method. Can be used in a QR code to download an eSIM profile. |
| `error_code` | string |  | Code indicating the failure if the download of the SIM Profile failed and the eSIM Profile is in `failed` state. |
| `error_message` | string |  | Error message describing the failure if the download of the SIM Profile failed and the eSIM Profile is in `failed` state. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the eSIM Profile resource. |

## supersim.v1.fleet

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Fleet resource. |
| `sid` | string |  | The unique string that we created to identify the Fleet resource. |
| `unique_name` | string |  | An application-defined string that uniquely identifies the resource. It can be used in place of the resource's `sid` in the URL to address the resource. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the Fleet resource. |
| `data_enabled` | boolean |  | Defines whether SIMs in the Fleet are capable of using 2G/3G/4G/LTE/CAT-M data connectivity. Defaults to `true`. |
| `data_limit` | integer |  | The total data usage (download and upload combined) in Megabytes that each Super SIM assigned to the Fleet can consume during a billing period (normally one month). Value must be between 1MB (1) and 2TB (2,000,000). Defaults to 250MB. |
| `data_metering` | `fleet_enum_data_metering` |  |  |
| `sms_commands_enabled` | boolean |  | Defines whether SIMs in the Fleet are capable of sending and receiving machine-to-machine SMS via Commands. Defaults to `false`. |
| `sms_commands_url` | string (uri) |  | The URL that will receive a webhook when a Super SIM in the Fleet is used to send an SMS from your device to the SMS Commands number. Your server should respond with an HTTP status code in the 200 range; any response body will be ignored. |
| `sms_commands_method` | string (http-method) enum: GET, POST |  | A string representing the HTTP method to use when making a request to `sms_commands_url`. Can be one of `POST` or `GET`. Defaults to `POST`. |
| `network_access_profile_sid` | string |  | The SID of the Network Access Profile that controls which cellular networks the Fleet's SIMs can connect to. |
| `ip_commands_url` | string (uri) |  | The URL that will receive a webhook when a Super SIM in the Fleet is used to send an IP Command from your device to a special IP address. Your server should respond with an HTTP status code in the 200 range; any response body will be ignored. |
| `ip_commands_method` | string (http-method) enum: GET, POST |  | A string representing the HTTP method to use when making a request to `ip_commands_url`. Can be one of `POST` or `GET`. Defaults to `POST`. |

## supersim.v1.ip_command

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the IP Command resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the IP Command resource. |
| `sim_sid` | string |  | The SID of the [Super SIM](https://www.twilio.com/docs/iot/supersim/api/sim-resource) that this IP Command was sent to or from. |
| `sim_iccid` | string |  | The [ICCID](https://en.wikipedia.org/wiki/Subscriber_identity_module#ICCID) of the [Super SIM](https://www.twilio.com/docs/iot/supersim/api/sim-resource) that this IP Command was sent to or from. |
| `status` | `ip_command_enum_status` |  |  |
| `direction` | `ip_command_enum_direction` |  |  |
| `device_ip` | string |  | The IP address of the device that the IP Command was sent to or received from. For an IP Command sent to a Super SIM, `device_ip` starts out as `null`, and once the IP Command is “sent”, the `device_ip` will be filled out. An IP Command sent from a Super SIM have its `device_ip` always set. |
| `device_port` | integer |  | For an IP Command sent to a Super SIM, it would be the destination port of the IP message. For an IP Command sent from a Super SIM, it would be the source port of the IP message. |
| `payload_type` | `ip_command_enum_payload_type` |  |  |
| `payload` | string |  | The payload that is carried in the IP/UDP message. The payload can be encoded in either text or binary format. For text payload, UTF-8 encoding must be used. For an IP Command sent to a Super SIM, the payload is appended to the IP/UDP message “as is”. The payload should not exceed 1300 bytes. For an IP Command sent from a Super SIM, the payload from the received IP/UDP message is extracted and sent in binary encoding. For an IP Command sent from a Super SIM, the payload should not exceed 1300 bytes. If it is larger than 1300 bytes, there might be fragmentation on the upstream and the message may appear truncated. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the IP Command resource. |

## supersim.v1.network

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Network resource. |
| `friendly_name` | string |  | A human readable identifier of this resource. |
| `url` | string (uri) |  | The absolute URL of the Network resource. |
| `iso_country` | string |  | The [ISO country code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) of the Network resource. |
| `identifiers` | array of |  | Array of objects identifying the [MCC-MNCs](https://en.wikipedia.org/wiki/Mobile_country_code) that are included in the Network resource. |

## supersim.v1.network_access_profile

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that identifies the Network Access Profile resource. |
| `unique_name` | string |  | An application-defined string that uniquely identifies the resource. It can be used in place of the resource's `sid` in the URL to address the resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that the Network Access Profile belongs to. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the Network Access Profile resource. |
| `links` | object (uri-map) |  |  |

## supersim.v1.network_access_profile.network_access_profile_network

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that identifies the Network resource. |
| `network_access_profile_sid` | string |  | The unique string that identifies the Network resource's Network Access Profile resource. |
| `friendly_name` | string |  | A human readable identifier of the Network this resource refers to. |
| `iso_country` | string |  | The [ISO country code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) of the Network resource. |
| `identifiers` | array of |  | Array of objects identifying the [MCC-MNCs](https://en.wikipedia.org/wiki/Mobile_country_code) that are included in the Network resource. |
| `url` | string (uri) |  | The absolute URL of the Network resource. |

## supersim.v1.settings_update

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique identifier of this Settings Update. |
| `iccid` | string |  | The [ICCID](https://en.wikipedia.org/wiki/SIM_card#ICCID) associated with the SIM. |
| `sim_sid` | string |  | The SID of the Super SIM to which this Settings Update was applied. |
| `status` | `settings_update_enum_status` |  |  |
| `packages` | array of |  | Array containing the different Settings Packages that will be applied to the SIM after the update completes. Each object within the array indicates the name and the version of the Settings Package that will be on the SIM if the update is successful. |
| `date_completed` | string (date-time) |  | The time, given in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format, when the update successfully completed and the new settings were applied to the SIM. |
| `date_created` | string (date-time) |  | The date that this Settings Update was created, given in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date that this Settings Update was updated, given in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |

## supersim.v1.sim

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that identifies the Sim resource. |
| `unique_name` | string |  | An application-defined string that uniquely identifies the resource. It can be used in place of the resource's `sid` in the URL to address the resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that the Super SIM belongs to. |
| `iccid` | string |  | The [ICCID](https://en.wikipedia.org/wiki/Subscriber_identity_module#ICCID) associated with the SIM. |
| `status` | `sim_enum_status` |  |  |
| `fleet_sid` | string |  | The unique ID of the Fleet configured for this SIM. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the Sim Resource. |
| `links` | object (uri-map) |  |  |

## supersim.v1.sim.billing_period

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The SID of the Billing Period. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) the Super SIM belongs to. |
| `sim_sid` | string |  | The SID of the Super SIM the Billing Period belongs to. |
| `start_time` | string (date-time) |  | The start time of the Billing Period specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `end_time` | string (date-time) |  | The end time of the Billing Period specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `period_type` | `billing_period_enum_bp_type` |  |  |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |

## supersim.v1.sim.sim_ip_address

| Field | Type | Required | Description |
|---|---|---|---|
| `ip_address` | string |  | IP address assigned to the given Super SIM |
| `ip_address_version` | `sim_ip_address_enum_ip_address_version` |  |  |

## supersim.v1.sms_command

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the SMS Command resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the SMS Command resource. |
| `sim_sid` | string |  | The SID of the [SIM](https://www.twilio.com/docs/iot/supersim/api/sim-resource) that this SMS Command was sent to or from. |
| `payload` | string |  | The message body of the SMS Command sent to or from the SIM. For text mode messages, this can be up to 160 characters. |
| `status` | `sms_command_enum_status` |  |  |
| `direction` | `sms_command_enum_direction` |  |  |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the SMS Command resource. |

## supersim.v1.usage_record

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that incurred the usage. |
| `sim_sid` | string |  | SID of a Sim resource to which the UsageRecord belongs. Value will only be present when either a value for the `Sim` query parameter is provided or when UsageRecords are grouped by `sim`. Otherwise, the value will be `null`. |
| `network_sid` | string |  | SID of the Network resource the usage occurred on. Value will only be present when either a value for the `Network` query parameter is provided or when UsageRecords are grouped by `network`. Otherwise, the value will be `null`. |
| `fleet_sid` | string |  | SID of the Fleet resource the usage occurred on. Value will only be present when either a value for the `Fleet` query parameter is provided or when UsageRecords are grouped by `fleet`. Otherwise, the value will be `null`. |
| `iso_country` | string (iso-country-code) |  | Alpha-2 ISO Country Code that the usage occurred in. Value will only be present when either a value for the `IsoCountry` query parameter is provided or when UsageRecords are grouped by `isoCountry`. Otherwise, the value will be `null`. |
| `period` | object |  | The time period for which the usage is reported. The period is represented as a pair of `start_time` and `end_time` timestamps specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `data_upload` | integer (int64) |  | Total data uploaded in bytes, aggregated by the query parameters. |
| `data_download` | integer (int64) |  | Total data downloaded in bytes, aggregated by the query parameters. |
| `data_total` | integer (int64) |  | Total of data_upload and data_download. |
| `data_total_billed` | number |  | Total amount in the `billed_unit` that was charged for the data uploaded or downloaded. Will return 0 for usage prior to February 1, 2022. Value may be 0 despite `data_total` being greater than 0 if the data usage is still being processed by Twilio's billing system. Refer to [Data Usage Processing](https://www.twilio.com/docs/iot/supersim/api/usage-record-resource#data-usage-processing) for more details. |
| `billed_unit` | string (currency) |  | The currency in which the billed amounts are measured, specified in the 3 letter ISO 4127 format (e.g. `USD`, `EUR`, `JPY`). This can be null when data_toal_billed is 0 and we do not yet have billing information for the corresponding data usage. Refer to [Data Usage Processing](https://www.twilio.com/docs/iot/supersim/api/usage-record-resource#data-usage-processing) for more details. |

## usage_record_enum_granularity

Time-based grouping that UsageRecords should be aggregated by. Can be: `hour`, `day`, or `all`. Default is `all`. `all` returns one UsageRecord that describes the usage for the entire period.

Type: string enum: hour, day, all

## usage_record_enum_group

Dimension over which to aggregate usage records. Can be: `sim`, `fleet`, `network`, `isoCountry`. Default is to not aggregate across any of these dimensions, UsageRecords will be aggregated into the time buckets described by the `Granularity` parameter.

Type: string enum: sim, fleet, network, isoCountry

## usage_record_enum_sort_by

Type: string enum: time

