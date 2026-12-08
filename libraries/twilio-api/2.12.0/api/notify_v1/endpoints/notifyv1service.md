# Twilio - Notify 1.0.0 — NotifyV1Service

## GET /v1/Services

operationId: `ListService`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `FriendlyName` | query | string |  | The string that identifies the Service resources to read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services

operationId: `CreateService`

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | A descriptive string that you create to describe the resource. It can be up to 64 characters long. |
| `ApnCredentialSid` | string |  | The SID of the [Credential](https://www.twilio.com/docs/notify/api/credential-resource) to use for APN Bindings. |
| `GcmCredentialSid` | string |  | The SID of the [Credential](https://www.twilio.com/docs/notify/api/credential-resource) to use for GCM Bindings. |
| `MessagingServiceSid` | string |  | The SID of the [Messaging Service](https://www.twilio.com/docs/sms/quickstart#messaging-services) to use for SMS Bindings. This parameter must be set in order to send SMS notifications. |
| `FacebookMessengerPageId` | string |  | Deprecated. |
| `DefaultApnNotificationProtocolVersion` | string |  | The protocol version to use for sending APNS notifications. Can be overridden on a Binding by Binding basis when creating a [Binding](https://www.twilio.com/docs/notify/api/binding-resource) resource. |
| `DefaultGcmNotificationProtocolVersion` | string |  | The protocol version to use for sending GCM notifications. Can be overridden on a Binding by Binding basis when creating a [Binding](https://www.twilio.com/docs/notify/api/binding-resource) resource. |
| `FcmCredentialSid` | string |  | The SID of the [Credential](https://www.twilio.com/docs/notify/api/credential-resource) to use for FCM Bindings. |
| `DefaultFcmNotificationProtocolVersion` | string |  | The protocol version to use for sending FCM notifications. Can be overridden on a Binding by Binding basis when creating a [Binding](https://www.twilio.com/docs/notify/api/binding-resource) resource. |
| `LogEnabled` | boolean |  | Whether to log notifications. Can be: `true` or `false` and the default is `true`. |
| `AlexaSkillId` | string |  | Deprecated. |
| `DefaultAlexaNotificationProtocolVersion` | string |  | Deprecated. |
| `DeliveryCallbackUrl` | string |  | URL to send delivery status callback. |
| `DeliveryCallbackEnabled` | boolean |  | Callback configuration that enables delivery callbacks, default false |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `notify.v1.service` |

## GET /v1/Services/{Sid}

operationId: `FetchService`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Service resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `notify.v1.service` |

## POST /v1/Services/{Sid}

operationId: `UpdateService`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Service resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | A descriptive string that you create to describe the resource. It can be up to 64 characters long. |
| `ApnCredentialSid` | string |  | The SID of the [Credential](https://www.twilio.com/docs/notify/api/credential-resource) to use for APN Bindings. |
| `GcmCredentialSid` | string |  | The SID of the [Credential](https://www.twilio.com/docs/notify/api/credential-resource) to use for GCM Bindings. |
| `MessagingServiceSid` | string |  | The SID of the [Messaging Service](https://www.twilio.com/docs/sms/quickstart#messaging-services) to use for SMS Bindings. This parameter must be set in order to send SMS notifications. |
| `FacebookMessengerPageId` | string |  | Deprecated. |
| `DefaultApnNotificationProtocolVersion` | string |  | The protocol version to use for sending APNS notifications. Can be overridden on a Binding by Binding basis when creating a [Binding](https://www.twilio.com/docs/notify/api/binding-resource) resource. |
| `DefaultGcmNotificationProtocolVersion` | string |  | The protocol version to use for sending GCM notifications. Can be overridden on a Binding by Binding basis when creating a [Binding](https://www.twilio.com/docs/notify/api/binding-resource) resource. |
| `FcmCredentialSid` | string |  | The SID of the [Credential](https://www.twilio.com/docs/notify/api/credential-resource) to use for FCM Bindings. |
| `DefaultFcmNotificationProtocolVersion` | string |  | The protocol version to use for sending FCM notifications. Can be overridden on a Binding by Binding basis when creating a [Binding](https://www.twilio.com/docs/notify/api/binding-resource) resource. |
| `LogEnabled` | boolean |  | Whether to log notifications. Can be: `true` or `false` and the default is `true`. |
| `AlexaSkillId` | string |  | Deprecated. |
| `DefaultAlexaNotificationProtocolVersion` | string |  | Deprecated. |
| `DeliveryCallbackUrl` | string |  | URL to send delivery status callback. |
| `DeliveryCallbackEnabled` | boolean |  | Callback configuration that enables delivery callbacks, default false |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `notify.v1.service` |

## DELETE /v1/Services/{Sid}

operationId: `DeleteService`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Service resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
