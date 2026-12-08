# Twilio - Conversations 1.0.0 — ConversationsV1AddressConfiguration

## GET /v1/Configuration/Addresses

operationId: `ListConfigurationAddress`

Retrieve a list of address configurations for an account

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Type` | query | string |  | Filter the address configurations by its type. This value can be one of: `whatsapp`, `sms`. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 50. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Configuration/Addresses

operationId: `CreateConfigurationAddress`

Create a new address configuration

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Type` | `configuration_address_enum_type` | yes |  |
| `Address` | string | yes | The unique address to be configured. The address can be a whatsapp address or phone number |
| `FriendlyName` | string |  | The human-readable name of this configuration, limited to 256 characters. Optional. |
| `AutoCreation.Enabled` | boolean |  | Enable/Disable auto-creating conversations for messages to this address |
| `AutoCreation.Type` | `configuration_address_enum_auto_creation_type` |  |  |
| `AutoCreation.ConversationServiceSid` | string |  | Conversation Service for the auto-created conversation. If not set, the conversation is created in the default service. |
| `AutoCreation.WebhookUrl` | string |  | For type `webhook`, the url for the webhook request. |
| `AutoCreation.WebhookMethod` | `configuration_address_enum_method` |  |  |
| `AutoCreation.WebhookFilters` | array of string |  | The list of events, firing webhook event for this Conversation. Values can be any of the following: `onMessageAdded`, `onMessageUpdated`, `onMessageRemoved`, `onConversationUpdated`, `onConversationStateUpdated`, `onConversationRemoved`, `onParticipantAdded`, `onParticipantUpdated`, `onParticipantRemoved`, `onDeliveryUpdated` |
| `AutoCreation.StudioFlowSid` | string |  | For type `studio`, the studio flow SID where the webhook should be sent to. |
| `AutoCreation.StudioRetryCount` | integer |  | For type `studio`, number of times to retry the webhook request |
| `AddressCountry` | string |  | An ISO 3166-1 alpha-2n country code which the address belongs to. This is currently only applicable to short code addresses. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `conversations.v1.configuration_address` |

## GET /v1/Configuration/Addresses/{Sid}

operationId: `FetchConfigurationAddress`

Fetch an address configuration 

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Address Configuration resource. This value can be either the `sid` or the `address` of the configuration |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.configuration_address` |

## POST /v1/Configuration/Addresses/{Sid}

operationId: `UpdateConfigurationAddress`

Update an existing address configuration

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Address Configuration resource. This value can be either the `sid` or the `address` of the configuration |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | The human-readable name of this configuration, limited to 256 characters. Optional. |
| `AutoCreation.Enabled` | boolean |  | Enable/Disable auto-creating conversations for messages to this address |
| `AutoCreation.Type` | `configuration_address_enum_auto_creation_type` |  |  |
| `AutoCreation.ConversationServiceSid` | string |  | Conversation Service for the auto-created conversation. If not set, the conversation is created in the default service. |
| `AutoCreation.WebhookUrl` | string |  | For type `webhook`, the url for the webhook request. |
| `AutoCreation.WebhookMethod` | `configuration_address_enum_method` |  |  |
| `AutoCreation.WebhookFilters` | array of string |  | The list of events, firing webhook event for this Conversation. Values can be any of the following: `onMessageAdded`, `onMessageUpdated`, `onMessageRemoved`, `onConversationUpdated`, `onConversationStateUpdated`, `onConversationRemoved`, `onParticipantAdded`, `onParticipantUpdated`, `onParticipantRemoved`, `onDeliveryUpdated` |
| `AutoCreation.StudioFlowSid` | string |  | For type `studio`, the studio flow SID where the webhook should be sent to. |
| `AutoCreation.StudioRetryCount` | integer |  | For type `studio`, number of times to retry the webhook request |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.configuration_address` |

## DELETE /v1/Configuration/Addresses/{Sid}

operationId: `DeleteConfigurationAddress`

Remove an existing address configuration

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Address Configuration resource. This value can be either the `sid` or the `address` of the configuration |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
