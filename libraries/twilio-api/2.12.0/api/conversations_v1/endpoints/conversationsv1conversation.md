# Twilio - Conversations 1.0.0 — ConversationsV1Conversation

## GET /v1/Conversations

operationId: `ListConversation`

Retrieve a list of conversations in your account's default service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `StartDate` | query | string |  | Specifies the beginning of the date range for filtering Conversations based on their creation date. Conversations that were created on or after this date will be included in the results. The date must be in ISO8601 format, specifically starting at the beginning of the specified date (YYYY-MM-DDT00:00:00Z), for precise filtering. This parameter can be combined with other filters. If this filter is used, the returned list is sorted by latest conversation creation date in descending order. |
| `EndDate` | query | string |  | Defines the end of the date range for filtering conversations by their creation date. Only conversations that were created on or before this date will appear in the results. The date must be in ISO8601 format, specifically capturing up to the end of the specified date (YYYY-MM-DDT23:59:59Z), to ensure that conversations from the entire end day are included. This parameter can be combined with other filters. If this filter is used, the returned list is sorted by latest conversation creation date in descending order. |
| `State` | query | `conversation_enum_state` |  | State for sorting and filtering list of Conversations. Can be `active`, `inactive` or `closed` |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 100. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Conversations

operationId: `CreateConversation`

Create a new conversation in your account's default service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `X-Twilio-Webhook-Enabled` | header | `conversation_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | The human-readable name of this conversation, limited to 256 characters. Optional. |
| `UniqueName` | string |  | An application-defined string that uniquely identifies the resource. It can be used to address the resource in place of the resource's `sid` in the URL. |
| `DateCreated` | string (date-time) |  | The date that this resource was created. |
| `DateUpdated` | string (date-time) |  | The date that this resource was last updated. |
| `MessagingServiceSid` | string |  | The unique ID of the [Messaging Service](https://www.twilio.com/docs/messaging/api/service-resource) this conversation belongs to. |
| `Attributes` | string |  | An optional string metadata field you can use to store any data you wish. The string value must contain structurally valid JSON if specified. **Note** that if the attributes are not set "{}" will be returned. |
| `State` | `conversation_enum_state` |  |  |
| `Timers.Inactive` | string |  | ISO8601 duration when conversation will be switched to `inactive` state. Minimum value for this timer is 1 minute. |
| `Timers.Closed` | string |  | ISO8601 duration when conversation will be switched to `closed` state. Minimum value for this timer is 10 minutes. |
| `Bindings.Email.Address` | string |  | The default email address that will be used when sending outbound emails in this conversation. |
| `Bindings.Email.Name` | string |  | The default name that will be used when sending outbound emails in this conversation. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `conversations.v1.conversation` |

## GET /v1/Conversations/{Sid}

operationId: `FetchConversation`

Fetch a conversation from your account's default service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this resource. Can also be the `unique_name` of the Conversation. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.conversation` |

## POST /v1/Conversations/{Sid}

operationId: `UpdateConversation`

Update an existing conversation in your account's default service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this resource. Can also be the `unique_name` of the Conversation. |
| `X-Twilio-Webhook-Enabled` | header | `conversation_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | The human-readable name of this conversation, limited to 256 characters. Optional. |
| `DateCreated` | string (date-time) |  | The date that this resource was created. |
| `DateUpdated` | string (date-time) |  | The date that this resource was last updated. |
| `Attributes` | string |  | An optional string metadata field you can use to store any data you wish. The string value must contain structurally valid JSON if specified. **Note** that if the attributes are not set "{}" will be returned. |
| `MessagingServiceSid` | string |  | The unique ID of the [Messaging Service](https://www.twilio.com/docs/messaging/api/service-resource) this conversation belongs to. |
| `State` | `conversation_enum_state` |  |  |
| `Timers.Inactive` | string |  | ISO8601 duration when conversation will be switched to `inactive` state. Minimum value for this timer is 1 minute. |
| `Timers.Closed` | string |  | ISO8601 duration when conversation will be switched to `closed` state. Minimum value for this timer is 10 minutes. |
| `UniqueName` | string |  | An application-defined string that uniquely identifies the resource. It can be used to address the resource in place of the resource's `sid` in the URL. |
| `Bindings.Email.Address` | string |  | The default email address that will be used when sending outbound emails in this conversation. |
| `Bindings.Email.Name` | string |  | The default name that will be used when sending outbound emails in this conversation. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.conversation` |

## DELETE /v1/Conversations/{Sid}

operationId: `DeleteConversation`

Remove a conversation from your account's default service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this resource. Can also be the `unique_name` of the Conversation. |
| `X-Twilio-Webhook-Enabled` | header | `conversation_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Services/{ChatServiceSid}/Conversations

operationId: `ListServiceConversation`

Retrieve a list of conversations in your service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Conversation resource is associated with. |
| `StartDate` | query | string |  | Specifies the beginning of the date range for filtering Conversations based on their creation date. Conversations that were created on or after this date will be included in the results. The date must be in ISO8601 format, specifically starting at the beginning of the specified date (YYYY-MM-DDT00:00:00Z), for precise filtering. This parameter can be combined with other filters. If this filter is used, the returned list is sorted by latest conversation creation date in descending order. |
| `EndDate` | query | string |  | Defines the end of the date range for filtering conversations by their creation date. Only conversations that were created on or before this date will appear in the results. The date must be in ISO8601 format, specifically capturing up to the end of the specified date (YYYY-MM-DDT23:59:59Z), to ensure that conversations from the entire end day are included. This parameter can be combined with other filters. If this filter is used, the returned list is sorted by latest conversation creation date in descending order. |
| `State` | query | `service_conversation_enum_state` |  | State for sorting and filtering list of Conversations. Can be `active`, `inactive` or `closed` |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 100. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services/{ChatServiceSid}/Conversations

operationId: `CreateServiceConversation`

Create a new conversation in your service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Conversation resource is associated with. |
| `X-Twilio-Webhook-Enabled` | header | `service_conversation_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | The human-readable name of this conversation, limited to 256 characters. Optional. |
| `UniqueName` | string |  | An application-defined string that uniquely identifies the resource. It can be used to address the resource in place of the resource's `sid` in the URL. |
| `Attributes` | string |  | An optional string metadata field you can use to store any data you wish. The string value must contain structurally valid JSON if specified. **Note** that if the attributes are not set "{}" will be returned. |
| `MessagingServiceSid` | string |  | The unique ID of the [Messaging Service](https://www.twilio.com/docs/messaging/api/service-resource) this conversation belongs to. |
| `DateCreated` | string (date-time) |  | The date that this resource was created. |
| `DateUpdated` | string (date-time) |  | The date that this resource was last updated. |
| `State` | `service_conversation_enum_state` |  |  |
| `Timers.Inactive` | string |  | ISO8601 duration when conversation will be switched to `inactive` state. Minimum value for this timer is 1 minute. |
| `Timers.Closed` | string |  | ISO8601 duration when conversation will be switched to `closed` state. Minimum value for this timer is 10 minutes. |
| `Bindings.Email.Address` | string |  | The default email address that will be used when sending outbound emails in this conversation. |
| `Bindings.Email.Name` | string |  | The default name that will be used when sending outbound emails in this conversation. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `conversations.v1.service.service_conversation` |

## GET /v1/Services/{ChatServiceSid}/Conversations/{Sid}

operationId: `FetchServiceConversation`

Fetch a conversation from your service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Conversation resource is associated with. |
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this resource. Can also be the `unique_name` of the Conversation. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.service.service_conversation` |

## POST /v1/Services/{ChatServiceSid}/Conversations/{Sid}

operationId: `UpdateServiceConversation`

Update an existing conversation in your service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Conversation resource is associated with. |
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this resource. Can also be the `unique_name` of the Conversation. |
| `X-Twilio-Webhook-Enabled` | header | `service_conversation_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | The human-readable name of this conversation, limited to 256 characters. Optional. |
| `DateCreated` | string (date-time) |  | The date that this resource was created. |
| `DateUpdated` | string (date-time) |  | The date that this resource was last updated. |
| `Attributes` | string |  | An optional string metadata field you can use to store any data you wish. The string value must contain structurally valid JSON if specified. **Note** that if the attributes are not set "{}" will be returned. |
| `MessagingServiceSid` | string |  | The unique ID of the [Messaging Service](https://www.twilio.com/docs/messaging/api/service-resource) this conversation belongs to. |
| `State` | `service_conversation_enum_state` |  |  |
| `Timers.Inactive` | string |  | ISO8601 duration when conversation will be switched to `inactive` state. Minimum value for this timer is 1 minute. |
| `Timers.Closed` | string |  | ISO8601 duration when conversation will be switched to `closed` state. Minimum value for this timer is 10 minutes. |
| `UniqueName` | string |  | An application-defined string that uniquely identifies the resource. It can be used to address the resource in place of the resource's `sid` in the URL. |
| `Bindings.Email.Address` | string |  | The default email address that will be used when sending outbound emails in this conversation. |
| `Bindings.Email.Name` | string |  | The default name that will be used when sending outbound emails in this conversation. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.service.service_conversation` |

## DELETE /v1/Services/{ChatServiceSid}/Conversations/{Sid}

operationId: `DeleteServiceConversation`

Remove a conversation from your service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Conversation resource is associated with. |
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this resource. Can also be the `unique_name` of the Conversation. |
| `X-Twilio-Webhook-Enabled` | header | `service_conversation_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
