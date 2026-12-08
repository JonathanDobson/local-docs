# Twilio - Routes 1.0.0 — schemas

## routes.v2.phone_number

| Field | Type | Required | Description |
|---|---|---|---|
| `phone_number` | string |  | The phone number in E.164 format |
| `url` | string (uri) |  | The absolute URL of the resource. |
| `sid` | string |  | A 34 character string that uniquely identifies the Inbound Processing Region assignments for this phone number. |
| `account_sid` | string |  | The unique SID identifier of the Account. |
| `friendly_name` | string |  | A human readable description of the Inbound Processing Region assignments for this phone number, up to 64 characters. |
| `voice_region` | string |  | The Inbound Processing Region used for this phone number for voice. |
| `date_created` | string (date-time) |  | The date that this phone number was assigned an Inbound Processing Region, given in ISO 8601 format. |
| `date_updated` | string (date-time) |  | The date that the Inbound Processing Region was updated for this phone number, given in ISO 8601 format. |

## routes.v2.sip_domain

| Field | Type | Required | Description |
|---|---|---|---|
| `sip_domain` | string |  |  |
| `url` | string (uri) |  |  |
| `sid` | string |  |  |
| `account_sid` | string |  |  |
| `friendly_name` | string |  |  |
| `voice_region` | string |  |  |
| `date_created` | string (date-time) |  |  |
| `date_updated` | string (date-time) |  |  |

## routes.v2.trunks

| Field | Type | Required | Description |
|---|---|---|---|
| `sip_trunk_domain` | string |  | The absolute URL of the SIP Trunk |
| `url` | string (uri) |  | The absolute URL of the resource. |
| `sid` | string |  | A 34 character string that uniquely identifies the Inbound Processing Region assignments for this SIP Trunk. |
| `account_sid` | string |  | The unique SID identifier of the Account. |
| `friendly_name` | string |  | A human readable description of the Inbound Processing Region assignments for this SIP Trunk, up to 64 characters. |
| `voice_region` | string |  | The Inbound Processing Region used for this SIP Trunk for voice. |
| `date_created` | string (date-time) |  | The date that this SIP Trunk was assigned an Inbound Processing Region, given in ISO 8601 format. |
| `date_updated` | string (date-time) |  | The date that the Inbound Processing Region was updated for this SIP Trunk, given in ISO 8601 format. |

