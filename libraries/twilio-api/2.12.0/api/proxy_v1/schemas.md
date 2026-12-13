# Twilio - Proxy 1.0.0 — schemas

## interaction_enum_resource_status

The inbound resource status of the Interaction. Will always be `delivered` for messages and `in-progress` for calls.

Type: string enum: accepted, answered, busy, canceled, completed, deleted, delivered, delivery-unknown, failed, in-progress, initiated, no-answer

## interaction_enum_type

The Type of the Interaction. Can be: `message`, `voice` or `unknown`.

Type: string enum: message, voice, unknown

## message_interaction_enum_resource_status

Always empty for created Message Interactions.

Type: string enum: accepted, answered, busy, canceled, completed, deleted, delivered, delivery-unknown, failed, in-progress, initiated, no-answer

## message_interaction_enum_type

The Type of Message Interaction. This value is always `message`.

Type: string enum: message, voice, unknown

## proxy.v1.service

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Service resource. |
| `unique_name` | string |  | An application-defined string that uniquely identifies the resource. This value must be 191 characters or fewer in length and be unique. Supports UTF-8 characters. **This value should not have PII.** |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Service resource. |
| `chat_instance_sid` | string |  | The SID of the Chat Service Instance managed by Proxy Service. The Chat Service enables Proxy to forward SMS and channel messages to this chat instance. This is a one-to-one relationship. |
| `callback_url` | string (uri) |  | The URL we call when the interaction status changes. |
| `default_ttl` | integer |  | The default `ttl` value for Sessions created in the Service. The TTL (time to live) is measured in seconds after the Session's last create or last Interaction. The default value of `0` indicates an unlimited Session length. You can override a Session's default TTL value by setting its `ttl` value. |
| `number_selection_behavior` | `service_enum_number_selection_behavior` |  |  |
| `geo_match_level` | `service_enum_geo_match_level` |  |  |
| `intercept_callback_url` | string (uri) |  | The URL we call on each interaction. If we receive a 403 status, we block the interaction; otherwise the interaction continues. |
| `out_of_session_callback_url` | string (uri) |  | The URL we call when an inbound call or SMS action occurs on a closed or non-existent Session. If your server (or a Twilio [function](https://www.twilio.com/en-us/serverless/functions)) responds with valid [TwiML](https://www.twilio.com/docs/voice/twiml), we will process it. This means it is possible, for example, to play a message for a call, send an automated text message response, or redirect a call to another Phone Number. See [Out-of-Session Callback Response Guide](https://www.twilio.com/docs/proxy/out-session-callback-response-guide) for more information. |
| `date_created` | string (date-time) |  | The [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date and time in GMT when the resource was created. |
| `date_updated` | string (date-time) |  | The [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date and time in GMT when the resource was last updated. |
| `url` | string (uri) |  | The absolute URL of the Service resource. |
| `links` | object (uri-map) |  | The URLs of resources related to the Service. |

## proxy.v1.service.phone_number

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the PhoneNumber resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the PhoneNumber resource. |
| `service_sid` | string |  | The SID of the PhoneNumber resource's parent [Service](https://www.twilio.com/docs/proxy/api/service) resource. |
| `date_created` | string (date-time) |  | The [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date and time in GMT when the resource was created. |
| `date_updated` | string (date-time) |  | The [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date and time in GMT when the resource was last updated. |
| `phone_number` | string (phone-number) |  | The phone number in [E.164](https://www.twilio.com/docs/glossary/what-e164) format, which consists of a + followed by the country code and subscriber number. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `iso_country` | string |  | The ISO Country Code for the phone number. |
| `capabilities` | object (phone-number-capabilities) |  | The capabilities of the phone number. |
| `url` | string (uri) |  | The absolute URL of the PhoneNumber resource. |
| `is_reserved` | boolean |  | Whether the phone number should be reserved and not be assigned to a participant using proxy pool logic. See [Reserved Phone Numbers](https://www.twilio.com/docs/proxy/reserved-phone-numbers) for more information. |
| `in_use` | integer |  | The number of open session assigned to the number. See the [How many Phone Numbers do I need?](https://www.twilio.com/docs/proxy/phone-numbers-needed) guide for more information. |

## proxy.v1.service.session

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Session resource. |
| `service_sid` | string |  | The SID of the [Service](https://www.twilio.com/docs/proxy/api/service) the session is associated with. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Session resource. |
| `date_started` | string (date-time) |  | The [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date when the Session started. |
| `date_ended` | string (date-time) |  | The [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date when the Session ended. |
| `date_last_interaction` | string (date-time) |  | The [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date when the Session last had an interaction. |
| `date_expiry` | string (date-time) |  | The [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date when the Session should expire. If this is value is present, it overrides the `ttl` value. |
| `unique_name` | string |  | An application-defined string that uniquely identifies the resource. This value must be 191 characters or fewer in length and be unique. Supports UTF-8 characters. **This value should not have PII.** |
| `status` | `session_enum_status` |  |  |
| `closed_reason` | string |  | The reason the Session ended. |
| `ttl` | integer |  | The time, in seconds, when the session will expire. The time is measured from the last Session create or the Session's last Interaction. |
| `mode` | `session_enum_mode` |  |  |
| `date_created` | string (date-time) |  | The [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date and time in GMT when the resource was created. |
| `date_updated` | string (date-time) |  | The [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date and time in GMT when the resource was last updated. |
| `url` | string (uri) |  | The absolute URL of the Session resource. |
| `links` | object (uri-map) |  | The URLs of resources related to the Session. |

## proxy.v1.service.session.interaction

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Interaction resource. |
| `session_sid` | string |  | The SID of the parent [Session](https://www.twilio.com/docs/proxy/api/session) resource. |
| `service_sid` | string |  | The SID of the parent [Service](https://www.twilio.com/docs/proxy/api/service) resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Interaction resource. |
| `data` | string |  | A JSON string that includes the message body of message interactions (e.g. `{"body": "hello"}`) or the call duration (when available) of a call (e.g. `{"duration": "5"}`). |
| `type` | `interaction_enum_type` |  |  |
| `inbound_participant_sid` | string |  | The SID of the inbound [Participant](https://www.twilio.com/docs/proxy/api/participant) resource. |
| `inbound_resource_sid` | string |  | The SID of the inbound resource; either the [Call](https://www.twilio.com/docs/voice/api/call-resource) or [Message](https://www.twilio.com/docs/sms/api/message-resource). |
| `inbound_resource_status` | `interaction_enum_resource_status` |  |  |
| `inbound_resource_type` | string |  | The inbound resource type. Can be [Call](https://www.twilio.com/docs/voice/api/call-resource) or [Message](https://www.twilio.com/docs/sms/api/message-resource). |
| `inbound_resource_url` | string (uri) |  | The URL of the Twilio inbound resource |
| `outbound_participant_sid` | string |  | The SID of the outbound [Participant](https://www.twilio.com/docs/proxy/api/participant)). |
| `outbound_resource_sid` | string |  | The SID of the outbound resource; either the [Call](https://www.twilio.com/docs/voice/api/call-resource) or [Message](https://www.twilio.com/docs/sms/api/message-resource). |
| `outbound_resource_status` | `interaction_enum_resource_status` |  |  |
| `outbound_resource_type` | string |  | The outbound resource type. Can be: [Call](https://www.twilio.com/docs/voice/api/call-resource) or [Message](https://www.twilio.com/docs/sms/api/message-resource). |
| `outbound_resource_url` | string (uri) |  | The URL of the Twilio outbound resource. |
| `date_created` | string (date-time) |  | The [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date and time in GMT when the Interaction was created. |
| `date_updated` | string (date-time) |  | The [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date and time in GMT when the resource was last updated. |
| `url` | string (uri) |  | The absolute URL of the Interaction resource. |

## proxy.v1.service.session.participant

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Participant resource. |
| `session_sid` | string |  | The SID of the parent [Session](https://www.twilio.com/docs/proxy/api/session) resource. |
| `service_sid` | string |  | The SID of the resource's parent [Service](https://www.twilio.com/docs/proxy/api/service) resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Participant resource. |
| `friendly_name` | string |  | The string that you assigned to describe the participant. This value must be 255 characters or fewer. Supports UTF-8 characters. **This value should not have PII.** |
| `identifier` | string |  | The phone number or channel identifier of the Participant. This value must be 191 characters or fewer. Supports UTF-8 characters. |
| `proxy_identifier` | string |  | The phone number or short code (masked number) of the participant's partner. The participant will call or message the partner participant at this number. |
| `proxy_identifier_sid` | string |  | The SID of the Proxy Identifier assigned to the Participant. |
| `date_deleted` | string (date-time) |  | The [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date when the Participant was removed from the session. |
| `date_created` | string (date-time) |  | The [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date and time in GMT when the resource was created. |
| `date_updated` | string (date-time) |  | The [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date and time in GMT when the resource was last updated. |
| `url` | string (uri) |  | The absolute URL of the Participant resource. |
| `links` | object (uri-map) |  | The URLs to resources related the participant. |

## proxy.v1.service.session.participant.message_interaction

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the MessageInteraction resource. |
| `session_sid` | string |  | The SID of the parent [Session](https://www.twilio.com/docs/proxy/api/session) resource. |
| `service_sid` | string |  | The SID of the parent [Service](https://www.twilio.com/docs/proxy/api/service) resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the MessageInteraction resource. |
| `data` | string |  | A JSON string that includes the message body sent to the participant. (e.g. `{"body": "hello"}`) |
| `type` | `message_interaction_enum_type` |  |  |
| `participant_sid` | string |  | The SID of the [Participant](https://www.twilio.com/docs/proxy/api/participant) resource. |
| `inbound_participant_sid` | string |  | Always empty for created Message Interactions. |
| `inbound_resource_sid` | string |  | Always empty for created Message Interactions. |
| `inbound_resource_status` | `message_interaction_enum_resource_status` |  |  |
| `inbound_resource_type` | string |  | Always empty for created Message Interactions. |
| `inbound_resource_url` | string (uri) |  | Always empty for created Message Interactions. |
| `outbound_participant_sid` | string |  | The SID of the outbound [Participant](https://www.twilio.com/docs/proxy/api/participant) resource. |
| `outbound_resource_sid` | string |  | The SID of the outbound [Message](https://www.twilio.com/docs/sms/api/message-resource) resource. |
| `outbound_resource_status` | `message_interaction_enum_resource_status` |  |  |
| `outbound_resource_type` | string |  | The outbound resource type. This value is always `Message`. |
| `outbound_resource_url` | string (uri) |  | The URL of the Twilio message resource. |
| `date_created` | string (date-time) |  | The [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date and time in GMT when the resource was created. |
| `date_updated` | string (date-time) |  | The [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date and time in GMT when the resource was last updated. |
| `url` | string (uri) |  | The absolute URL of the MessageInteraction resource. |

## service_enum_geo_match_level

Where a proxy number must be located relative to the participant identifier. Can be: `country`, `area-code`, or `extended-area-code`. The default value is `country` and more specific areas than `country` are only available in North America.

Type: string enum: area-code, overlay, radius, country

## service_enum_number_selection_behavior

The preference for Proxy Number selection in the Service instance. Can be: `prefer-sticky` or `avoid-sticky`. `prefer-sticky` means that we will try and select the same Proxy Number for a given participant if they have previous [Sessions](https://www.twilio.com/docs/proxy/api/session), but we will not fail if that Proxy Number cannot be used.  `avoid-sticky` means that we will try to use different Proxy Numbers as long as that is possible within a given pool rather than try and use a previously assigned number.

Type: string enum: avoid-sticky, prefer-sticky

## session_enum_mode

The Mode of the Session. Can be: `message-only`, `voice-only`, or `voice-and-message`.

Type: string enum: message-only, voice-only, voice-and-message

## session_enum_status

The status of the Session. Can be: `open`, `in-progress`, `closed`, `failed`, or `unknown`.

Type: string enum: open, in-progress, closed, failed, unknown

