# Twilio - Conversations 1.0.0 — ConversationsV1User

## GET /v1/Services/{ChatServiceSid}/Users

operationId: `ListServiceUser`

Retrieve a list of all conversation users in your service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) to read the User resources from. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 50. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services/{ChatServiceSid}/Users

operationId: `CreateServiceUser`

Add a new conversation user to your service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the User resource is associated with. |
| `X-Twilio-Webhook-Enabled` | header | `service_user_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Identity` | string | yes | The application-defined string that uniquely identifies the resource's User within the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource). This value is often a username or an email address, and is case-sensitive. |
| `FriendlyName` | string |  | The string that you assigned to describe the resource. |
| `Attributes` | string |  | The JSON Object string that stores application-specific data. If attributes have not been set, `{}` is returned. |
| `RoleSid` | string |  | The SID of a service-level [Role](https://www.twilio.com/docs/conversations/api/role-resource) to assign to the user. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `conversations.v1.service.service_user` |

## GET /v1/Services/{ChatServiceSid}/Users/{Sid}

operationId: `FetchServiceUser`

Fetch a conversation user from your service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) to fetch the User resource from. |
| `Sid` | path | string | yes | The SID of the User resource to fetch. This value can be either the `sid` or the `identity` of the User resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.service.service_user` |

## POST /v1/Services/{ChatServiceSid}/Users/{Sid}

operationId: `UpdateServiceUser`

Update an existing conversation user in your service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the User resource is associated with. |
| `Sid` | path | string | yes | The SID of the User resource to update. This value can be either the `sid` or the `identity` of the User resource to update. |
| `X-Twilio-Webhook-Enabled` | header | `service_user_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | The string that you assigned to describe the resource. |
| `Attributes` | string |  | The JSON Object string that stores application-specific data. If attributes have not been set, `{}` is returned. |
| `RoleSid` | string |  | The SID of a service-level [Role](https://www.twilio.com/docs/conversations/api/role-resource) to assign to the user. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.service.service_user` |

## DELETE /v1/Services/{ChatServiceSid}/Users/{Sid}

operationId: `DeleteServiceUser`

Remove a conversation user from your service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) to delete the User resource from. |
| `Sid` | path | string | yes | The SID of the User resource to delete. This value can be either the `sid` or the `identity` of the User resource to delete. |
| `X-Twilio-Webhook-Enabled` | header | `service_user_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Users

operationId: `ListUser`

Retrieve a list of all conversation users in your account's default service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 50. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Users

operationId: `CreateUser`

Add a new conversation user to your account's default service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `X-Twilio-Webhook-Enabled` | header | `user_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Identity` | string | yes | The application-defined string that uniquely identifies the resource's User within the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource). This value is often a username or an email address, and is case-sensitive. |
| `FriendlyName` | string |  | The string that you assigned to describe the resource. |
| `Attributes` | string |  | The JSON Object string that stores application-specific data. If attributes have not been set, `{}` is returned. |
| `RoleSid` | string |  | The SID of a service-level [Role](https://www.twilio.com/docs/conversations/api/role-resource) to assign to the user. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `conversations.v1.user` |

## GET /v1/Users/{Sid}

operationId: `FetchUser`

Fetch a conversation user from your account's default service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the User resource to fetch. This value can be either the `sid` or the `identity` of the User resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.user` |

## POST /v1/Users/{Sid}

operationId: `UpdateUser`

Update an existing conversation user in your account's default service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the User resource to update. This value can be either the `sid` or the `identity` of the User resource to update. |
| `X-Twilio-Webhook-Enabled` | header | `user_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | The string that you assigned to describe the resource. |
| `Attributes` | string |  | The JSON Object string that stores application-specific data. If attributes have not been set, `{}` is returned. |
| `RoleSid` | string |  | The SID of a service-level [Role](https://www.twilio.com/docs/conversations/api/role-resource) to assign to the user. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.user` |

## DELETE /v1/Users/{Sid}

operationId: `DeleteUser`

Remove a conversation user from your account's default service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the User resource to delete. This value can be either the `sid` or the `identity` of the User resource to delete. |
| `X-Twilio-Webhook-Enabled` | header | `user_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
