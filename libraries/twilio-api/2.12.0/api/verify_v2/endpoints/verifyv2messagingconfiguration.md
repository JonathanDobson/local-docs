# Twilio - Verify 1.0.0 — VerifyV2MessagingConfiguration

## GET /v2/Services/{ServiceSid}/MessagingConfigurations

operationId: `ListMessagingConfiguration`

Retrieve a list of all Messaging Configurations for a Service.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/verify/api/service) that the resource is associated with. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v2/Services/{ServiceSid}/MessagingConfigurations

operationId: `CreateMessagingConfiguration`

Create a new MessagingConfiguration for a service.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/verify/api/service) that the resource is associated with. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Country` | string | yes | The [ISO-3166-1](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) country code of the country this configuration will be applied to. If this is a global configuration, Country will take the value `all`. |
| `MessagingServiceSid` | string | yes | The SID of the [Messaging Service](https://www.twilio.com/docs/messaging/api/service-resource) to be used to send SMS to the country of this configuration. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `verify.v2.service.messaging_configuration` |

## GET /v2/Services/{ServiceSid}/MessagingConfigurations/{Country}

operationId: `FetchMessagingConfiguration`

Fetch a specific MessagingConfiguration.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/verify/api/service) that the resource is associated with. |
| `Country` | path | string | yes | The [ISO-3166-1](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) country code of the country this configuration will be applied to. If this is a global configuration, Country will take the value `all`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `verify.v2.service.messaging_configuration` |

## POST /v2/Services/{ServiceSid}/MessagingConfigurations/{Country}

operationId: `UpdateMessagingConfiguration`

Update a specific MessagingConfiguration

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/verify/api/service) that the resource is associated with. |
| `Country` | path | string | yes | The [ISO-3166-1](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) country code of the country this configuration will be applied to. If this is a global configuration, Country will take the value `all`. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `MessagingServiceSid` | string | yes | The SID of the [Messaging Service](https://www.twilio.com/docs/messaging/api/service-resource) to be used to send SMS to the country of this configuration. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `verify.v2.service.messaging_configuration` |

## DELETE /v2/Services/{ServiceSid}/MessagingConfigurations/{Country}

operationId: `DeleteMessagingConfiguration`

Delete a specific MessagingConfiguration.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/verify/api/service) that the resource is associated with. |
| `Country` | path | string | yes | The [ISO-3166-1](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) country code of the country this configuration will be applied to. If this is a global configuration, Country will take the value `all`. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
