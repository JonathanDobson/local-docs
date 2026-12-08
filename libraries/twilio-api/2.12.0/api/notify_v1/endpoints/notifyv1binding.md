# Twilio - Notify 1.0.0 — NotifyV1Binding

## GET /v1/Services/{ServiceSid}/Bindings/{Sid}

operationId: `FetchBinding`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/notify/api/service-resource) to fetch the resource from. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Binding resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `notify.v1.service.binding` |

## DELETE /v1/Services/{ServiceSid}/Bindings/{Sid}

operationId: `DeleteBinding`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/notify/api/service-resource) to delete the resource from. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Binding resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Services/{ServiceSid}/Bindings

operationId: `ListBinding`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/notify/api/service-resource) to read the resource from. |
| `StartDate` | query | string (date) |  | Only include usage that has occurred on or after this date. Specify the date in GMT and format as `YYYY-MM-DD`. |
| `EndDate` | query | string (date) |  | Only include usage that occurred on or before this date. Specify the date in GMT and format as `YYYY-MM-DD`. |
| `Identity` | query | array of string |  | The [User](https://www.twilio.com/docs/chat/rest/user-resource)'s `identity` value of the resources to read. |
| `Tag` | query | array of string |  | Only list Bindings that have all of the specified Tags. The following implicit tags are available: `all`, `apn`, `fcm`, `gcm`, `sms`, `facebook-messenger`. Up to 5 tags are allowed. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services/{ServiceSid}/Bindings

operationId: `CreateBinding`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/notify/api/service-resource) to create the resource under. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Identity` | string | yes | The `identity` value that uniquely identifies the new resource's [User](https://www.twilio.com/docs/chat/rest/user-resource) within the [Service](https://www.twilio.com/docs/notify/api/service-resource). Up to 20 Bindings can be created for the same Identity in a given Service. |
| `BindingType` | `binding_enum_binding_type` | yes |  |
| `Address` | string | yes | The channel-specific address. For APNS, the device token. For FCM and GCM, the registration token. For SMS, a phone number in E.164 format. For Facebook Messenger, the Messenger ID of the user or a phone number in E.164 format. |
| `Tag` | array of string |  | A tag that can be used to select the Bindings to notify. Repeat this parameter to specify more than one tag, up to a total of 20 tags. |
| `NotificationProtocolVersion` | string |  | The protocol version to use to send the notification. This defaults to the value of `default_xxxx_notification_protocol_version` for the protocol in the [Service](https://www.twilio.com/docs/notify/api/service-resource). The current version is `"3"` for `apn`, `fcm`, and `gcm` type Bindings. The parameter is not applicable to `sms` and `facebook-messenger` type Bindings as the data format is fixed. |
| `CredentialSid` | string |  | The SID of the [Credential](https://www.twilio.com/docs/notify/api/credential-resource) resource to be used to send notifications to this Binding. If present, this overrides the Credential specified in the Service resource. Applies to only `apn`, `fcm`, and `gcm` type Bindings. |
| `Endpoint` | string |  | Deprecated. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `notify.v1.service.binding` |
