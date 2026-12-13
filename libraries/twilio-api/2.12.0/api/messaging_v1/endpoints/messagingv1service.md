# Twilio - Messaging 1.0.0 — MessagingV1Service

## GET /v1/Services

operationId: `ListService`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. A page token is specific to other filters provided, namely FriendlyNameQuery and/or SenderSidQuery. Changing those parameters will invalidate a page token and result in a failed request. |
| `FriendlyNameQuery` | query | string |  | Optional case-insensitive filter on the Messaging Service friendly name, between 3 and 255 characters; returns an empty list if none match. Matches any substring of the name. Not supported for accounts with 100,000 or more Messaging Services; those requests are rejected with a 400. |
| `SenderSidQuery` | query | string |  | Optional filter returning only the Messaging Service the given sender is currently associated with; returns an empty list if the sender is not associated with any service. Accepts a Phone Number (PN), Short Code (SC), Alpha Sender (AI), or Channel Sender (XE) sid. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services

operationId: `CreateService`

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes | A descriptive string that you create to describe the resource. It can be up to 64 characters long. |
| `InboundRequestUrl` | string (uri) |  | The URL we call using `inbound_method` when a message is received by any phone number or short code in the Service. When this property is `null`, receiving inbound messages is disabled. All messages sent to the Twilio phone number or short code will not be logged and received on the Account. If the `use_inbound_webhook_on_number` field is enabled then the webhook url defined on the phone number will override the `inbound_request_url` defined for the Messaging Service. |
| `InboundMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `inbound_request_url`. Can be `GET` or `POST` and the default is `POST`. |
| `FallbackUrl` | string (uri) |  | The URL that we call using `fallback_method` if an error occurs while retrieving or executing the TwiML from the Inbound Request URL. If the `use_inbound_webhook_on_number` field is enabled then the webhook url defined on the phone number will override the `fallback_url` defined for the Messaging Service. |
| `FallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `fallback_url`. Can be: `GET` or `POST`. |
| `StatusCallback` | string (uri) |  | The URL we should call to [pass status updates](https://www.twilio.com/docs/sms/api/message-resource#message-status-values) about message delivery. |
| `StickySender` | boolean |  | Whether to enable [Sticky Sender](https://www.twilio.com/docs/messaging/services#sticky-sender) on the Service instance. |
| `MmsConverter` | boolean |  | Whether to enable the [MMS Converter](https://www.twilio.com/docs/messaging/services#mms-converter) for messages sent through the Service instance. |
| `SmartEncoding` | boolean |  | Whether to enable [Smart Encoding](https://www.twilio.com/docs/messaging/services#smart-encoding) for messages sent through the Service instance. |
| `ScanMessageContent` | `service_enum_scan_message_content` |  |  |
| `FallbackToLongCode` | boolean |  | [OBSOLETE] Former feature used to fallback to long code sender after certain short code message failures. |
| `AreaCodeGeomatch` | boolean |  | Whether to enable [Area Code Geomatch](https://www.twilio.com/docs/messaging/services#area-code-geomatch) on the Service Instance. |
| `ValidityPeriod` | integer |  | How long, in seconds, messages sent from the Service are valid. Can be an integer from `1` to `36,000`. Default value is `36,000`. |
| `SynchronousValidation` | boolean |  | Reserved. |
| `Usecase` | string |  | A string that describes the scenario in which the Messaging Service will be used. Possible values are `notifications`, `marketing`, `verification`, `discussion`, `poll`, `undeclared`. |
| `UseInboundWebhookOnNumber` | boolean |  | A boolean value that indicates either the webhook url configured on the phone number will be used or `inbound_request_url`/`fallback_url` url will be called when a message is received from the phone number. If this field is enabled then the webhook url defined on the phone number will override the `inbound_request_url`/`fallback_url` defined for the Messaging Service. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `messaging.v1.service` |

## GET /v1/Services/{Sid}

operationId: `FetchService`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Service resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `messaging.v1.service` |

## POST /v1/Services/{Sid}

operationId: `UpdateService`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Service resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | A descriptive string that you create to describe the resource. It can be up to 64 characters long. |
| `InboundRequestUrl` | string (uri) |  | The URL we call using `inbound_method` when a message is received by any phone number or short code in the Service. When this property is `null`, receiving inbound messages is disabled. All messages sent to the Twilio phone number or short code will not be logged and received on the Account. If the `use_inbound_webhook_on_number` field is enabled then the webhook url defined on the phone number will override the `inbound_request_url` defined for the Messaging Service. |
| `InboundMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `inbound_request_url`. Can be `GET` or `POST` and the default is `POST`. |
| `FallbackUrl` | string (uri) |  | The URL that we call using `fallback_method` if an error occurs while retrieving or executing the TwiML from the Inbound Request URL. If the `use_inbound_webhook_on_number` field is enabled then the webhook url defined on the phone number will override the `fallback_url` defined for the Messaging Service. |
| `FallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `fallback_url`. Can be: `GET` or `POST`. |
| `StatusCallback` | string (uri) |  | The URL we should call to [pass status updates](https://www.twilio.com/docs/sms/api/message-resource#message-status-values) about message delivery. |
| `StickySender` | boolean |  | Whether to enable [Sticky Sender](https://www.twilio.com/docs/messaging/services#sticky-sender) on the Service instance. |
| `MmsConverter` | boolean |  | Whether to enable the [MMS Converter](https://www.twilio.com/docs/messaging/services#mms-converter) for messages sent through the Service instance. |
| `SmartEncoding` | boolean |  | Whether to enable [Smart Encoding](https://www.twilio.com/docs/messaging/services#smart-encoding) for messages sent through the Service instance. |
| `ScanMessageContent` | `service_enum_scan_message_content` |  |  |
| `FallbackToLongCode` | boolean |  | [OBSOLETE] Former feature used to fallback to long code sender after certain short code message failures. |
| `AreaCodeGeomatch` | boolean |  | Whether to enable [Area Code Geomatch](https://www.twilio.com/docs/messaging/services#area-code-geomatch) on the Service Instance. |
| `ValidityPeriod` | integer |  | How long, in seconds, messages sent from the Service are valid. Can be an integer from `1` to `36,000`. Default value is `36,000`. |
| `SynchronousValidation` | boolean |  | Reserved. |
| `Usecase` | string |  | A string that describes the scenario in which the Messaging Service will be used. Possible values are `notifications`, `marketing`, `verification`, `discussion`, `poll`, `undeclared`. |
| `UseInboundWebhookOnNumber` | boolean |  | A boolean value that indicates either the webhook url configured on the phone number will be used or `inbound_request_url`/`fallback_url` url will be called when a message is received from the phone number. If this field is enabled then the webhook url defined on the phone number will override the `inbound_request_url`/`fallback_url` defined for the Messaging Service. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `messaging.v1.service` |

## DELETE /v1/Services/{Sid}

operationId: `DeleteService`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Service resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
