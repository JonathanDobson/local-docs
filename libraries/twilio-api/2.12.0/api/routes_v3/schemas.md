# Twilio - Routes 1.0.0 — schemas

## routes.v3.phone_number

| Field | Type | Required | Description |
|---|---|---|---|
| `phoneNumber` | string |  | The phone number in E.164 format |
| `url` | string (uri) |  | The absolute URL of the resource. |
| `accountSid` | string |  | The unique SID identifier of the Account. |
| `friendlyName` | string |  | A human readable description of the Inbound Processing Region assignments for this phone number, up to 64 characters. |
| `voiceRegion` | string |  | The Inbound Processing Region used for this phone number for voice. |
| `messagingRegion` | string |  | The Inbound Processing Region used for this phone number for messaging. |
| `dateCreated` | string (date-time) |  | The date that this phone number was assigned an Inbound Processing Region, given in ISO 8601 format. |
| `dateUpdated` | string (date-time) |  | The date that the Inbound Processing Region was updated for this phone number, given in ISO 8601 format. |

## routes.v3.rcs

| Field | Type | Required | Description |
|---|---|---|---|
| `agentId` | string |  | The RCS agent ID, in the format `agent_name_12312321`. |
| `url` | string (uri) |  | The absolute URL of the resource. |
| `accountSid` | string |  | The unique SID identifier of the Account. |
| `friendlyName` | string |  | A human readable description of the Inbound Processing Region assignment for this RCS agent, up to 64 characters. |
| `messagingRegion` | string enum: us1, ie1 |  | The Inbound Processing Region used for this RCS agent for messaging. |
| `dateCreated` | string (date-time) |  | The date that this RCS agent was assigned an Inbound Processing Region, given in ISO 8601 format. |
| `dateUpdated` | string (date-time) |  | The date that the Inbound Processing Region was updated for this RCS agent, given in ISO 8601 format. |

## routes.v3.regional_phone_number_item

Type: oneOf(`routes.v3.regional_phone_number_long_code`, `routes.v3.regional_phone_number_short_code`)

## routes.v3.regional_phone_number_long_code

| Field | Type | Required | Description |
|---|---|---|---|
| `numberE164` | string | yes | Phone number in E.164 format. |

## routes.v3.regional_phone_number_short_code

| Field | Type | Required | Description |
|---|---|---|---|
| `isoCountryCode` | string | yes | ISO country code. |
| `nationalNumber` | string | yes | National short code number. |

## routes.v3.short_code

| Field | Type | Required | Description |
|---|---|---|---|
| `isoCountryCode` | string |  | The ISO country code of the short code |
| `shortCode` | string |  | The short code |
| `url` | string (uri) |  | The absolute URL of the resource. |
| `accountSid` | string |  | The unique SID identifier of the Account. |
| `friendlyName` | string |  | A human readable description of the Inbound Processing Region assignment for this short code, up to 64 characters. |
| `messagingRegion` | string |  | The Inbound Processing Region used for this short code for messaging. |
| `dateCreated` | string (date-time) |  | The date that this short code was assigned an Inbound Processing Region, given in ISO 8601 format. |
| `dateUpdated` | string (date-time) |  | The date that the Inbound Processing Region was updated for this short code, given in ISO 8601 format. |

