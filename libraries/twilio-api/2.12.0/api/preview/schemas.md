# Twilio - Preview 1.0.0 — schemas

## authorization_document_enum_status

Status of an instance resource. It can hold one of the values: 1. opened 2. signing, 3. signed LOA, 4. canceled, 5. failed. See the section entitled [Status Values](https://www.twilio.com/docs/phone-numbers/hosted-numbers/hosted-numbers-api/authorization-document-resource#status-values) for more information on each of these statuses.

Type: string enum: opened, signing, signed, canceled, failed

## dependent_hosted_number_order_enum_status

Status of an instance resource. It can hold one of the values: 1. opened 2. signing, 3. signed LOA, 4. canceled, 5. failed. See the section entitled [Status Values](https://www.twilio.com/docs/phone-numbers/hosted-numbers/hosted-numbers-api/authorization-document-resource#status-values) for more information on each of these statuses.

Type: string enum: twilio-processing, received, pending-verification, verified, pending-loa, carrier-processing, testing, completed, failed, action-required

## dependent_hosted_number_order_enum_verification_type

The method used for verifying ownership of the number to be hosted. One of phone-call (default) or phone-bill.

Type: string enum: phone-call, phone-bill

## hosted_number_order_enum_status

Status of this resource. It can hold one of the values: 1. Twilio Processing 2. Received, 3. Pending LOA, 4. Carrier Processing, 5. Completed, 6. Action Required, 7. Failed. See the [HostedNumberOrders Status Values](https://www.twilio.com/docs/phone-numbers/hosted-numbers/hosted-numbers-api/hosted-number-order-resource#status-values) section for more information on each of these statuses.

Type: string enum: twilio-processing, received, pending-verification, verified, pending-loa, carrier-processing, testing, completed, failed, action-required

## hosted_number_order_enum_verification_type

The type of ownership verification required to move the number to a `verified` state. The verification methods are `phone-call` or `phone-bill`.

Type: string enum: phone-call, phone-bill

## preview.hosted_numbers.authorization_document

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | A 34 character string that uniquely identifies this AuthorizationDocument. |
| `address_sid` | string |  | A 34 character string that uniquely identifies the Address resource that is associated with this AuthorizationDocument. |
| `status` | `authorization_document_enum_status` |  |  |
| `email` | string |  | Email that this AuthorizationDocument will be sent to for signing. |
| `cc_emails` | array of string |  | Email recipients who will be informed when an Authorization Document has been sent and signed. |
| `date_created` | string (date-time) |  | The date this resource was created, given as [GMT RFC 2822](http://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time) |  | The date that this resource was updated, given as [GMT RFC 2822](http://www.ietf.org/rfc/rfc2822.txt) format. |
| `url` | string (uri) |  |  |
| `links` | object (uri-map) |  |  |

## preview.hosted_numbers.authorization_document.dependent_hosted_number_order

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | A 34 character string that uniquely identifies this Authorization Document |
| `account_sid` | string |  | The unique SID identifier of the Account. |
| `incoming_phone_number_sid` | string |  | A 34 character string that uniquely identifies the IncomingPhoneNumber resource created by this HostedNumberOrder. |
| `address_sid` | string |  | A 34 character string that uniquely identifies the Address resource that represents the address of the owner of this phone number. |
| `signing_document_sid` | string |  | A 34 character string that uniquely identifies the LOA document associated with this HostedNumberOrder. |
| `phone_number` | string (phone-number) |  | An E164 formatted phone number hosted by this HostedNumberOrder. |
| `capabilities` | object (phone-number-capabilities) |  | A mapping of capabilities this hosted phone number will have enabled on Twilio's platform. |
| `friendly_name` | string |  | A human readable description of this resource, up to 64 characters. |
| `unique_name` | string |  | Provides a unique and addressable name to be assigned to this HostedNumberOrder, assigned by the developer, to be optionally used in addition to SID. |
| `status` | `dependent_hosted_number_order_enum_status` |  |  |
| `failure_reason` | string |  | A message that explains why a hosted_number_order went to status "action-required" |
| `date_created` | string (date-time) |  | The date this resource was created, given as [GMT RFC 2822](http://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time) |  | The date that this resource was updated, given as [GMT RFC 2822](http://www.ietf.org/rfc/rfc2822.txt) format. |
| `verification_attempts` | integer |  | The number of attempts made to verify ownership of the phone number that is being hosted. |
| `email` | string |  | Email of the owner of this phone number that is being hosted. |
| `cc_emails` | array of string |  | Email recipients who will be informed when an Authorization Document has been sent and signed |
| `verification_type` | `dependent_hosted_number_order_enum_verification_type` |  |  |
| `verification_document_sid` | string |  | A 34 character string that uniquely identifies the Identity Document resource that represents the document for verifying ownership of the number to be hosted. |
| `extension` | string |  | A numerical extension to be used when making the ownership verification call. |
| `call_delay` | integer |  | A value between 0-30 specifying the number of seconds to delay initiating the ownership verification call. |
| `verification_code` | string |  | The digits passed during the ownership verification call. |
| `verification_call_sids` | array of string |  | A list of 34 character strings that are unique identifiers for the calls placed as part of ownership verification. |

## preview.hosted_numbers.hosted_number_order

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | A 34 character string that uniquely identifies this HostedNumberOrder. |
| `account_sid` | string |  | A 34 character string that uniquely identifies the account. |
| `incoming_phone_number_sid` | string |  | A 34 character string that uniquely identifies the [IncomingPhoneNumber](https://www.twilio.com/docs/phone-numbers/api/incomingphonenumber-resource) resource that represents the phone number being hosted. |
| `address_sid` | string |  | A 34 character string that uniquely identifies the Address resource that represents the address of the owner of this phone number. |
| `signing_document_sid` | string |  | A 34 character string that uniquely identifies the [Authorization Document](https://www.twilio.com/docs/phone-numbers/hosted-numbers/hosted-numbers-api/authorization-document-resource) the user needs to sign. |
| `phone_number` | string (phone-number) |  | Phone number to be hosted. This must be in [E.164](https://en.wikipedia.org/wiki/E.164) format, e.g., +16175551212 |
| `capabilities` | object (phone-number-capabilities) |  | Set of booleans describing the capabilities hosted on Twilio's platform. SMS is currently only supported. |
| `friendly_name` | string |  | A 64 character string that is a human-readable text that describes this resource. |
| `unique_name` | string |  | Provides a unique and addressable name to be assigned to this HostedNumberOrder, assigned by the developer, to be optionally used in addition to SID. |
| `status` | `hosted_number_order_enum_status` |  |  |
| `failure_reason` | string |  | A message that explains why a hosted_number_order went to status "action-required" |
| `date_created` | string (date-time) |  | The date this resource was created, given as [GMT RFC 2822](http://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time) |  | The date that this resource was updated, given as [GMT RFC 2822](http://www.ietf.org/rfc/rfc2822.txt) format. |
| `verification_attempts` | integer |  | The number of attempts made to verify ownership of the phone number that is being hosted. |
| `email` | string |  | Email of the owner of this phone number that is being hosted. |
| `cc_emails` | array of string |  | A list of emails that LOA document for this HostedNumberOrder will be carbon copied to. |
| `url` | string (uri) |  | The URL of this HostedNumberOrder. |
| `verification_type` | `hosted_number_order_enum_verification_type` |  |  |
| `verification_document_sid` | string |  | A 34 character string that uniquely identifies the Identity Document resource that represents the document for verifying ownership of the number to be hosted. |
| `extension` | string |  | A numerical extension to be used when making the ownership verification call. |
| `call_delay` | integer |  | A value between 0-30 specifying the number of seconds to delay initiating the ownership verification call. |
| `verification_code` | string |  | A verification code provided in the response for a user to enter when they pick up the phone call. |
| `verification_call_sids` | array of string |  | A list of 34 character strings that are unique identifiers for the calls placed as part of ownership verification. |

## preview.marketplace.available_add_on

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the AvailableAddOn resource. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `description` | string |  | A short description of the Add-on's functionality. |
| `pricing_type` | string |  | How customers are charged for using this Add-on. |
| `configuration_schema` | object |  | The JSON object with the configuration that must be provided when installing a given Add-on. |
| `url` | string (uri) |  | The absolute URL of the resource. |
| `links` | object (uri-map) |  | The URLs of related resources. |

## preview.marketplace.available_add_on.available_add_on_extension

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the AvailableAddOnExtension resource. |
| `available_add_on_sid` | string |  | The SID of the AvailableAddOn resource to which this extension applies. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `product_name` | string |  | The name of the Product this Extension is used within. |
| `unique_name` | string |  | An application-defined string that uniquely identifies the resource. |
| `url` | string (uri) |  | The absolute URL of the resource. |

## preview.marketplace.installed_add_on

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the InstalledAddOn resource. This Sid can also be found in the Console on that specific Add-ons page as the 'Available Add-on Sid'. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the InstalledAddOn resource. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `description` | string |  | A short description of the Add-on's functionality. |
| `configuration` | object |  | The JSON object that represents the current configuration of installed Add-on. |
| `unique_name` | string |  | An application-defined string that uniquely identifies the resource. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the resource. |
| `links` | object (uri-map) |  | The URLs of related resources. |

## preview.marketplace.installed_add_on.installed_add_on_extension

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the InstalledAddOn Extension resource. |
| `installed_add_on_sid` | string |  | The SID of the InstalledAddOn resource to which this extension applies. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `product_name` | string |  | The name of the Product this Extension is used within. |
| `unique_name` | string |  | An application-defined string that uniquely identifies the resource. |
| `enabled` | boolean |  | Whether the Extension will be invoked. |
| `url` | string (uri) |  | The absolute URL of the resource. |

## preview.wireless.command

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  |  |
| `account_sid` | string |  |  |
| `device_sid` | string |  |  |
| `sim_sid` | string |  |  |
| `command` | string |  |  |
| `command_mode` | string |  |  |
| `status` | string |  |  |
| `direction` | string |  |  |
| `date_created` | string (date-time) |  |  |
| `date_updated` | string (date-time) |  |  |
| `url` | string (uri) |  |  |

## preview.wireless.rate_plan

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  |  |
| `unique_name` | string |  |  |
| `account_sid` | string |  |  |
| `friendly_name` | string |  |  |
| `data_enabled` | boolean |  |  |
| `data_metering` | string |  |  |
| `data_limit` | integer |  |  |
| `messaging_enabled` | boolean |  |  |
| `voice_enabled` | boolean |  |  |
| `national_roaming_enabled` | boolean |  |  |
| `international_roaming` | array of string |  |  |
| `date_created` | string (date-time) |  |  |
| `date_updated` | string (date-time) |  |  |
| `url` | string (uri) |  |  |

## preview.wireless.sim

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  |  |
| `unique_name` | string |  |  |
| `account_sid` | string |  |  |
| `rate_plan_sid` | string |  |  |
| `friendly_name` | string |  |  |
| `iccid` | string |  |  |
| `e_id` | string |  |  |
| `status` | string |  |  |
| `commands_callback_url` | string (uri) |  |  |
| `commands_callback_method` | string |  |  |
| `sms_fallback_method` | string (http-method) enum: GET, POST |  |  |
| `sms_fallback_url` | string (uri) |  |  |
| `sms_method` | string (http-method) enum: GET, POST |  |  |
| `sms_url` | string (uri) |  |  |
| `voice_fallback_method` | string (http-method) enum: GET, POST |  |  |
| `voice_fallback_url` | string (uri) |  |  |
| `voice_method` | string (http-method) enum: GET, POST |  |  |
| `voice_url` | string (uri) |  |  |
| `date_created` | string (date-time) |  |  |
| `date_updated` | string (date-time) |  |  |
| `url` | string (uri) |  |  |
| `links` | object (uri-map) |  |  |

## preview.wireless.sim.usage

| Field | Type | Required | Description |
|---|---|---|---|
| `sim_sid` | string |  |  |
| `sim_unique_name` | string |  |  |
| `account_sid` | string |  |  |
| `period` | object |  |  |
| `commands_usage` | object |  |  |
| `commands_costs` | object |  |  |
| `data_usage` | object |  |  |
| `data_costs` | object |  |  |
| `url` | string (uri) |  |  |

