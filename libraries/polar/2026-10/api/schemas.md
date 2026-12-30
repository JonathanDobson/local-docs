# Polar API 2026-10 — schemas

## Address

| Field | Type | Required | Description |
|---|---|---|---|
| `line1` | anyOf(string, null) |  |  |
| `line2` | anyOf(string, null) |  |  |
| `postal_code` | anyOf(string, null) |  |  |
| `city` | anyOf(string, null) |  |  |
| `state` | anyOf(string, null) |  |  |
| `country` | string enum: AD, AE, AF, AG, AI, AL, AM, AO, AQ, AR, AS, AT | yes |  |

## AddressDict

| Field | Type | Required | Description |
|---|---|---|---|
| `line1` | string |  |  |
| `line2` | string |  |  |
| `postal_code` | string |  |  |
| `city` | string |  |  |
| `state` | string |  |  |
| `country` | string | yes |  |

## AddressInput

| Field | Type | Required | Description |
|---|---|---|---|
| `line1` | anyOf(string, null) |  |  |
| `line2` | anyOf(string, null) |  |  |
| `postal_code` | anyOf(string, null) |  |  |
| `city` | anyOf(string, null) |  |  |
| `state` | anyOf(string, null) |  |  |
| `country` | string enum: AD, AE, AF, AG, AI, AL, AM, AO, AQ, AR, AS, AT | yes |  |

## AggregateField

Type: string

## AggregationFunction

Type: string enum: count, sum, max, min, avg, unique

## AlreadyActiveSubscriptionError

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## AlreadyCanceledSubscription

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## AmbiguousExternalCustomerID

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## AttachedCustomField

Schema of a custom field attached to a resource.

| Field | Type | Required | Description |
|---|---|---|---|
| `custom_field_id` | string (uuid4) | yes | ID of the custom field. |
| `custom_field` | `CustomField` | yes |  |
| `order` | integer | yes | Order of the custom field in the resource. |
| `required` | boolean | yes | Whether the value is required for this custom field. |

## AttachedCustomFieldCreate

Schema to attach a custom field to a resource.

| Field | Type | Required | Description |
|---|---|---|---|
| `custom_field_id` | string (uuid4) | yes | ID of the custom field to attach. |
| `required` | boolean | yes | Whether the value is required for this custom field. |

## AuthorizationCodeTokenRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `grant_type` | string | yes |  |
| `client_id` | string | yes |  |
| `client_secret` | string | yes |  |
| `code` | string | yes |  |
| `redirect_uri` | string (uri) | yes |  |

## AuthorizeOrganization

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes |  |
| `slug` | string | yes |  |
| `name` | string | yes |  |
| `avatar_url` | anyOf(string, null) | yes |  |

## AuthorizeResponseOrganization

| Field | Type | Required | Description |
|---|---|---|---|
| `client` | `OAuth2ClientPublic` | yes |  |
| `sub_type` | string | yes |  |
| `sub` | anyOf(`AuthorizeOrganization`, null) | yes |  |
| `scopes` | array of `Scope` | yes |  |
| `organizations` | array of `AuthorizeOrganization` | yes |  |
| `requires_single_organization` | boolean |  |  |
| `scope_display_names` | object |  |  |

## AuthorizeResponseUser

| Field | Type | Required | Description |
|---|---|---|---|
| `client` | `OAuth2ClientPublic` | yes |  |
| `sub_type` | string | yes |  |
| `sub` | anyOf(`AuthorizeUser`, null) | yes |  |
| `scopes` | array of `Scope` | yes |  |
| `organizations` | array of `AuthorizeOrganization` | yes |  |
| `requires_single_organization` | boolean |  |  |
| `scope_display_names` | object |  |  |

## AuthorizeUser

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes |  |
| `email` | string (email) | yes |  |
| `avatar_url` | anyOf(string, null) | yes |  |

## BadRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## BalanceCreditOrderEvent

An event created by Polar when an order is paid via customer balance.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `BalanceCreditOrderMetadata` | yes |  |

## BalanceCreditOrderMetadata

| Field | Type | Required | Description |
|---|---|---|---|
| `order_id` | string | yes |  |
| `product_id` | string |  |  |
| `subscription_id` | string |  |  |
| `amount` | integer | yes |  |
| `currency` | string | yes |  |
| `tax_amount` | integer | yes |  |
| `tax_state` | anyOf(string, null) |  |  |
| `tax_country` | anyOf(string, null) |  |  |
| `fee` | integer | yes |  |
| `exchange_rate` | number |  |  |

## BalanceDisputeEvent

An event created by Polar when an order is disputed.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `BalanceDisputeMetadata` | yes |  |

## BalanceDisputeMetadata

| Field | Type | Required | Description |
|---|---|---|---|
| `transaction_id` | string | yes |  |
| `dispute_id` | string | yes |  |
| `order_id` | string |  |  |
| `order_created_at` | string |  |  |
| `product_id` | string |  |  |
| `subscription_id` | string |  |  |
| `amount` | integer | yes |  |
| `currency` | string | yes |  |
| `presentment_amount` | integer | yes |  |
| `presentment_currency` | string | yes |  |
| `tax_amount` | integer | yes |  |
| `tax_state` | anyOf(string, null) |  |  |
| `tax_country` | anyOf(string, null) |  |  |
| `fee` | integer | yes |  |
| `exchange_rate` | number |  |  |

## BalanceDisputeReversalEvent

An event created by Polar when a dispute is won and funds are reinstated.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `BalanceDisputeMetadata` | yes |  |

## BalanceOrderEvent

An event created by Polar when an order is paid.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `BalanceOrderMetadata` | yes |  |

## BalanceOrderMetadata

| Field | Type | Required | Description |
|---|---|---|---|
| `transaction_id` | string | yes |  |
| `order_id` | string | yes |  |
| `product_id` | string |  |  |
| `subscription_id` | string |  |  |
| `amount` | integer | yes |  |
| `net_amount` | integer |  |  |
| `currency` | string | yes |  |
| `presentment_amount` | integer | yes |  |
| `presentment_currency` | string | yes |  |
| `tax_amount` | integer | yes |  |
| `tax_state` | anyOf(string, null) |  |  |
| `tax_country` | anyOf(string, null) |  |  |
| `fee` | integer | yes |  |
| `exchange_rate` | number |  |  |

## BalanceRefundEvent

An event created by Polar when an order is refunded.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `BalanceRefundMetadata` | yes |  |

## BalanceRefundMetadata

| Field | Type | Required | Description |
|---|---|---|---|
| `transaction_id` | string | yes |  |
| `refund_id` | string | yes |  |
| `order_id` | string |  |  |
| `order_created_at` | string |  |  |
| `product_id` | string |  |  |
| `subscription_id` | string |  |  |
| `amount` | integer | yes |  |
| `currency` | string | yes |  |
| `presentment_amount` | integer | yes |  |
| `presentment_currency` | string | yes |  |
| `refundable_amount` | integer |  |  |
| `tax_amount` | integer | yes |  |
| `tax_state` | anyOf(string, null) |  |  |
| `tax_country` | anyOf(string, null) |  |  |
| `fee` | integer | yes |  |
| `exchange_rate` | number |  |  |

## BalanceRefundReversalEvent

An event created by Polar when a refund is reverted.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `BalanceRefundMetadata` | yes |  |

## Benefit

Type: oneOf(`BenefitCustom`, `BenefitDiscord`, `BenefitGitHubRepository`, `BenefitDownloadables`, `BenefitLicenseKeys`, `BenefitMeterCredit`, `BenefitFeatureFlag`, `BenefitSlackSharedChannel`)

## BenefitCreate

Type: oneOf(`BenefitCustomCreate`, `BenefitDiscordCreate`, `BenefitGitHubRepositoryCreate`, `BenefitDownloadablesCreate`, `BenefitLicenseKeysCreate`, `BenefitMeterCreditCreate`, `BenefitFeatureFlagCreate`, `BenefitSlackSharedChannelCreate`)

## BenefitCustom

A benefit of type `custom`.

Use it to grant any kind of benefit that doesn't fit in the other types.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the benefit. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `type` | string | yes |  |
| `description` | string | yes | The description of the benefit. |
| `selectable` | boolean | yes | Whether the benefit is selectable when creating a product. |
| `deletable` | boolean | yes | Whether the benefit is deletable. |
| `is_deleted` | boolean | yes | Whether the benefit is deleted. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the benefit. |
| `metadata` | `MetadataOutputType` | yes |  |
| `visibility` | `BenefitVisibility` | yes | The visibility of the benefit in the customer portal. |
| `properties` | `BenefitCustomProperties` | yes |  |
| `visibility_configurable` | boolean | yes |  |

## BenefitCustomCreate

Schema to create a benefit of type `custom`.

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `type` | string | yes |  |
| `description` | string | yes | The description of the benefit. Will be displayed on products having this benefit. |
| `organization_id` | anyOf(string (uuid4), null) |  | The ID of the organization owning the benefit. **Required unless you use an organization token.** |
| `visibility` | anyOf(`BenefitVisibility`, null) |  | The visibility of the benefit in the customer portal. |
| `properties` | `BenefitCustomCreateProperties` | yes |  |

## BenefitCustomCreateProperties

Properties for creating a benefit of type `custom`.

| Field | Type | Required | Description |
|---|---|---|---|
| `note` | anyOf(anyOf(string, null), null) |  |  |

## BenefitCustomProperties

Properties for a benefit of type `custom`.

| Field | Type | Required | Description |
|---|---|---|---|
| `note` | anyOf(anyOf(string, null), null) | yes |  |

## BenefitCustomPublic

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the benefit. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `type` | string | yes |  |
| `description` | string | yes | The description of the benefit. |
| `selectable` | boolean | yes | Whether the benefit is selectable when creating a product. |
| `deletable` | boolean | yes | Whether the benefit is deletable. |
| `is_deleted` | boolean | yes | Whether the benefit is deleted. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the benefit. |

## BenefitCustomSubscriber

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the benefit. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `type` | string | yes |  |
| `description` | string | yes | The description of the benefit. |
| `selectable` | boolean | yes | Whether the benefit is selectable when creating a product. |
| `deletable` | boolean | yes | Whether the benefit is deletable. |
| `is_deleted` | boolean | yes | Whether the benefit is deleted. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the benefit. |
| `organization` | `BenefitSubscriberOrganization` | yes |  |
| `properties` | `BenefitCustomSubscriberProperties` | yes |  |

## BenefitCustomSubscriberProperties

Properties available to subscribers for a benefit of type `custom`.

| Field | Type | Required | Description |
|---|---|---|---|
| `note` | anyOf(anyOf(string, null), null) | yes |  |

## BenefitCustomUpdate

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `description` | anyOf(string, null) |  | The description of the benefit. Will be displayed on products having this benefit. |
| `visibility` | anyOf(`BenefitVisibility`, null) |  | The visibility of the benefit in the customer portal. |
| `type` | string | yes |  |
| `properties` | anyOf(`BenefitCustomProperties`, null) |  |  |

## BenefitCycledEvent

An event created by Polar when a benefit is cycled.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `BenefitGrantMetadata` | yes |  |

## BenefitDiscord

A benefit of type `discord`.

Use it to automatically invite your backers to a Discord server.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the benefit. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `type` | string | yes |  |
| `description` | string | yes | The description of the benefit. |
| `selectable` | boolean | yes | Whether the benefit is selectable when creating a product. |
| `deletable` | boolean | yes | Whether the benefit is deletable. |
| `is_deleted` | boolean | yes | Whether the benefit is deleted. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the benefit. |
| `metadata` | `MetadataOutputType` | yes |  |
| `visibility` | `BenefitVisibility` | yes | The visibility of the benefit in the customer portal. |
| `properties` | `BenefitDiscordProperties` | yes |  |
| `visibility_configurable` | boolean | yes |  |

## BenefitDiscordCreate

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `type` | string | yes |  |
| `description` | string | yes | The description of the benefit. Will be displayed on products having this benefit. |
| `organization_id` | anyOf(string (uuid4), null) |  | The ID of the organization owning the benefit. **Required unless you use an organization token.** |
| `visibility` | anyOf(`BenefitVisibility`, null) |  | The visibility of the benefit in the customer portal. |
| `properties` | `BenefitDiscordCreateProperties` | yes |  |

## BenefitDiscordCreateProperties

Properties to create a benefit of type `discord`.

| Field | Type | Required | Description |
|---|---|---|---|
| `guild_id` | string | yes | The ID of the Discord server. |
| `role_id` | string | yes | The ID of the Discord role to grant. |
| `kick_member` | boolean | yes | Whether to kick the member from the Discord server on revocation. |

## BenefitDiscordProperties

Properties for a benefit of type `discord`.

| Field | Type | Required | Description |
|---|---|---|---|
| `guild_id` | string | yes | The ID of the Discord server. |
| `role_id` | string | yes | The ID of the Discord role to grant. |
| `kick_member` | boolean | yes | Whether to kick the member from the Discord server on revocation. |

## BenefitDiscordPublic

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the benefit. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `type` | string | yes |  |
| `description` | string | yes | The description of the benefit. |
| `selectable` | boolean | yes | Whether the benefit is selectable when creating a product. |
| `deletable` | boolean | yes | Whether the benefit is deletable. |
| `is_deleted` | boolean | yes | Whether the benefit is deleted. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the benefit. |

## BenefitDiscordSubscriber

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the benefit. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `type` | string | yes |  |
| `description` | string | yes | The description of the benefit. |
| `selectable` | boolean | yes | Whether the benefit is selectable when creating a product. |
| `deletable` | boolean | yes | Whether the benefit is deletable. |
| `is_deleted` | boolean | yes | Whether the benefit is deleted. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the benefit. |
| `organization` | `BenefitSubscriberOrganization` | yes |  |
| `properties` | `BenefitDiscordSubscriberProperties` | yes |  |

## BenefitDiscordSubscriberProperties

Properties available to subscribers for a benefit of type `discord`.

| Field | Type | Required | Description |
|---|---|---|---|
| `guild_id` | string | yes | The ID of the Discord server. |

## BenefitDiscordUpdate

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `description` | anyOf(string, null) |  | The description of the benefit. Will be displayed on products having this benefit. |
| `type` | string | yes |  |
| `properties` | anyOf(`BenefitDiscordCreateProperties`, null) |  |  |

## BenefitDownloadableFile

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `organization_id` | string (uuid4) | yes |  |
| `name` | string | yes |  |
| `path` | string | yes |  |
| `mime_type` | string | yes |  |
| `size` | integer | yes |  |
| `storage_version` | anyOf(string, null) | yes |  |
| `checksum_etag` | anyOf(string, null) | yes |  |
| `checksum_sha256_base64` | anyOf(string, null) | yes |  |
| `checksum_sha256_hex` | anyOf(string, null) | yes |  |
| `last_modified_at` | anyOf(string (date-time), null) | yes |  |
| `version` | anyOf(string, null) | yes |  |
| `service` | string | yes |  |
| `is_uploaded` | boolean | yes |  |
| `created_at` | string (date-time) | yes |  |
| `flagged_malicious_at` | anyOf(string (date-time), null) | yes |  |
| `downloaders` | integer | yes | Number of distinct customers or members who downloaded the file. |
| `downloads` | integer | yes | Total number of downloads for the file. |
| `size_readable` | string | yes |  |

## BenefitDownloadables

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the benefit. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `type` | string | yes |  |
| `description` | string | yes | The description of the benefit. |
| `selectable` | boolean | yes | Whether the benefit is selectable when creating a product. |
| `deletable` | boolean | yes | Whether the benefit is deletable. |
| `is_deleted` | boolean | yes | Whether the benefit is deleted. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the benefit. |
| `metadata` | `MetadataOutputType` | yes |  |
| `visibility` | `BenefitVisibility` | yes | The visibility of the benefit in the customer portal. |
| `properties` | `BenefitDownloadablesProperties` | yes |  |
| `visibility_configurable` | boolean | yes |  |

## BenefitDownloadablesCreate

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `type` | string | yes |  |
| `description` | string | yes | The description of the benefit. Will be displayed on products having this benefit. |
| `organization_id` | anyOf(string (uuid4), null) |  | The ID of the organization owning the benefit. **Required unless you use an organization token.** |
| `visibility` | anyOf(`BenefitVisibility`, null) |  | The visibility of the benefit in the customer portal. |
| `properties` | `BenefitDownloadablesCreateProperties` | yes |  |

## BenefitDownloadablesCreateProperties

| Field | Type | Required | Description |
|---|---|---|---|
| `archived` | object |  |  |
| `files` | array of string (uuid4) | yes |  |

## BenefitDownloadablesProperties

| Field | Type | Required | Description |
|---|---|---|---|
| `archived` | object | yes |  |
| `files` | array of string (uuid4) | yes |  |

## BenefitDownloadablesPublic

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the benefit. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `type` | string | yes |  |
| `description` | string | yes | The description of the benefit. |
| `selectable` | boolean | yes | Whether the benefit is selectable when creating a product. |
| `deletable` | boolean | yes | Whether the benefit is deletable. |
| `is_deleted` | boolean | yes | Whether the benefit is deleted. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the benefit. |

## BenefitDownloadablesSubscriber

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the benefit. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `type` | string | yes |  |
| `description` | string | yes | The description of the benefit. |
| `selectable` | boolean | yes | Whether the benefit is selectable when creating a product. |
| `deletable` | boolean | yes | Whether the benefit is deletable. |
| `is_deleted` | boolean | yes | Whether the benefit is deleted. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the benefit. |
| `organization` | `BenefitSubscriberOrganization` | yes |  |
| `properties` | `BenefitDownloadablesSubscriberProperties` | yes |  |

## BenefitDownloadablesSubscriberProperties

| Field | Type | Required | Description |
|---|---|---|---|
| `active_files` | array of string (uuid4) | yes |  |

## BenefitDownloadablesUpdate

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `description` | anyOf(string, null) |  | The description of the benefit. Will be displayed on products having this benefit. |
| `type` | string | yes |  |
| `properties` | anyOf(`BenefitDownloadablesCreateProperties`, null) |  |  |

## BenefitFeatureFlag

A benefit of type `feature_flag`.

Use it to grant feature flags with key-value metadata
that can be queried via the API and webhooks.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the benefit. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `type` | string | yes |  |
| `description` | string | yes | The description of the benefit. |
| `selectable` | boolean | yes | Whether the benefit is selectable when creating a product. |
| `deletable` | boolean | yes | Whether the benefit is deletable. |
| `is_deleted` | boolean | yes | Whether the benefit is deleted. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the benefit. |
| `metadata` | `MetadataOutputType` | yes |  |
| `visibility` | `BenefitVisibility` | yes | The visibility of the benefit in the customer portal. |
| `properties` | `BenefitFeatureFlagProperties` | yes |  |
| `visibility_configurable` | boolean | yes |  |

## BenefitFeatureFlagCreate

Schema to create a benefit of type `feature_flag`.

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `type` | string | yes |  |
| `description` | string | yes | The description of the benefit. Will be displayed on products having this benefit. |
| `organization_id` | anyOf(string (uuid4), null) |  | The ID of the organization owning the benefit. **Required unless you use an organization token.** |
| `visibility` | anyOf(`BenefitVisibility`, null) |  | The visibility of the benefit in the customer portal. |
| `properties` | `BenefitFeatureFlagCreateProperties` | yes |  |

## BenefitFeatureFlagCreateProperties

Properties for creating a benefit of type `feature_flag`.

Type: object

## BenefitFeatureFlagProperties

Properties for a benefit of type `feature_flag`.

Type: object

## BenefitFeatureFlagPublic

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the benefit. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `type` | string | yes |  |
| `description` | string | yes | The description of the benefit. |
| `selectable` | boolean | yes | Whether the benefit is selectable when creating a product. |
| `deletable` | boolean | yes | Whether the benefit is deletable. |
| `is_deleted` | boolean | yes | Whether the benefit is deleted. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the benefit. |

## BenefitFeatureFlagSubscriber

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the benefit. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `type` | string | yes |  |
| `description` | string | yes | The description of the benefit. |
| `selectable` | boolean | yes | Whether the benefit is selectable when creating a product. |
| `deletable` | boolean | yes | Whether the benefit is deletable. |
| `is_deleted` | boolean | yes | Whether the benefit is deleted. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the benefit. |
| `organization` | `BenefitSubscriberOrganization` | yes |  |
| `properties` | `BenefitFeatureFlagSubscriberProperties` | yes |  |

## BenefitFeatureFlagSubscriberProperties

Properties available to subscribers for a benefit of type `feature_flag`.

Type: object

## BenefitFeatureFlagUpdate

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `description` | anyOf(string, null) |  | The description of the benefit. Will be displayed on products having this benefit. |
| `visibility` | anyOf(`BenefitVisibility`, null) |  | The visibility of the benefit in the customer portal. |
| `type` | string | yes |  |
| `properties` | anyOf(`BenefitFeatureFlagProperties`, null) |  |  |

## BenefitGitHubRepository

A benefit of type `github_repository`.

Use it to automatically invite your backers to a private GitHub repository.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the benefit. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `type` | string | yes |  |
| `description` | string | yes | The description of the benefit. |
| `selectable` | boolean | yes | Whether the benefit is selectable when creating a product. |
| `deletable` | boolean | yes | Whether the benefit is deletable. |
| `is_deleted` | boolean | yes | Whether the benefit is deleted. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the benefit. |
| `metadata` | `MetadataOutputType` | yes |  |
| `visibility` | `BenefitVisibility` | yes | The visibility of the benefit in the customer portal. |
| `properties` | `BenefitGitHubRepositoryProperties` | yes |  |
| `visibility_configurable` | boolean | yes |  |

## BenefitGitHubRepositoryCreate

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `type` | string | yes |  |
| `description` | string | yes | The description of the benefit. Will be displayed on products having this benefit. |
| `organization_id` | anyOf(string (uuid4), null) |  | The ID of the organization owning the benefit. **Required unless you use an organization token.** |
| `visibility` | anyOf(`BenefitVisibility`, null) |  | The visibility of the benefit in the customer portal. |
| `properties` | `BenefitGitHubRepositoryCreateProperties` | yes |  |

## BenefitGitHubRepositoryCreateProperties

Properties to create a benefit of type `github_repository`.

| Field | Type | Required | Description |
|---|---|---|---|
| `repository_owner` | string | yes | The owner of the repository. |
| `repository_name` | string | yes | The name of the repository. |
| `permission` | string enum: pull, triage, push, maintain, admin | yes | The permission level to grant. Read more about roles and their permissions on [GitHub documentation](https://docs.github.com/en/organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/repository-roles-for-an-organization#permissions-for-each-role). |

## BenefitGitHubRepositoryProperties

Properties for a benefit of type `github_repository`.

| Field | Type | Required | Description |
|---|---|---|---|
| `repository_owner` | string | yes | The owner of the repository. |
| `repository_name` | string | yes | The name of the repository. |
| `permission` | string enum: pull, triage, push, maintain, admin | yes | The permission level to grant. Read more about roles and their permissions on [GitHub documentation](https://docs.github.com/en/organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/repository-roles-for-an-organization#permissions-for-each-role). |

## BenefitGitHubRepositoryPublic

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the benefit. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `type` | string | yes |  |
| `description` | string | yes | The description of the benefit. |
| `selectable` | boolean | yes | Whether the benefit is selectable when creating a product. |
| `deletable` | boolean | yes | Whether the benefit is deletable. |
| `is_deleted` | boolean | yes | Whether the benefit is deleted. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the benefit. |

## BenefitGitHubRepositorySubscriber

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the benefit. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `type` | string | yes |  |
| `description` | string | yes | The description of the benefit. |
| `selectable` | boolean | yes | Whether the benefit is selectable when creating a product. |
| `deletable` | boolean | yes | Whether the benefit is deletable. |
| `is_deleted` | boolean | yes | Whether the benefit is deleted. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the benefit. |
| `organization` | `BenefitSubscriberOrganization` | yes |  |
| `properties` | `BenefitGitHubRepositorySubscriberProperties` | yes |  |

## BenefitGitHubRepositorySubscriberProperties

Properties available to subscribers for a benefit of type `github_repository`.

| Field | Type | Required | Description |
|---|---|---|---|
| `repository_owner` | string | yes | The owner of the repository. |
| `repository_name` | string | yes | The name of the repository. |

## BenefitGitHubRepositoryUpdate

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `description` | anyOf(string, null) |  | The description of the benefit. Will be displayed on products having this benefit. |
| `type` | string | yes |  |
| `properties` | anyOf(`BenefitGitHubRepositoryCreateProperties`, null) |  |  |

## BenefitGrant

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the grant. |
| `granted_at` | anyOf(string (date-time), null) |  | The timestamp when the benefit was granted. If `None`, the benefit is not granted. |
| `is_granted` | boolean | yes | Whether the benefit is granted. |
| `revoked_at` | anyOf(string (date-time), null) |  | The timestamp when the benefit was revoked. If `None`, the benefit is not revoked. |
| `is_revoked` | boolean | yes | Whether the benefit is revoked. |
| `subscription_id` | anyOf(string (uuid4), null) | yes | The ID of the subscription that granted this benefit. |
| `order_id` | anyOf(string (uuid4), null) | yes | The ID of the order that granted this benefit. |
| `customer_id` | string (uuid4) | yes | The ID of the customer concerned by this grant. |
| `member_id` | anyOf(string (uuid4), null) |  | The ID of the member concerned by this grant. |
| `benefit_id` | string (uuid4) | yes | The ID of the benefit concerned by this grant. |
| `error` | anyOf(`BenefitGrantError`, null) |  | The error information if the benefit grant failed with an unrecoverable error. |
| `customer` | `Customer` | yes |  |
| `member` | anyOf(`Member`, null) |  |  |
| `benefit` | `Benefit` | yes |  |
| `properties` | anyOf(`BenefitGrantDiscordProperties`, `BenefitGrantGitHubRepositoryProperties`, `BenefitGrantDownloadablesProperties`, `BenefitGrantLicenseKeysProperties`, `BenefitGrantCustomProperties`, `BenefitGrantFeatureFlagProperties`, `BenefitGrantSlackSharedChannelProperties`) | yes |  |

## BenefitGrantCustomProperties

Type: object

## BenefitGrantCustomWebhook

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the grant. |
| `granted_at` | anyOf(string (date-time), null) |  | The timestamp when the benefit was granted. If `None`, the benefit is not granted. |
| `is_granted` | boolean | yes | Whether the benefit is granted. |
| `revoked_at` | anyOf(string (date-time), null) |  | The timestamp when the benefit was revoked. If `None`, the benefit is not revoked. |
| `is_revoked` | boolean | yes | Whether the benefit is revoked. |
| `subscription_id` | anyOf(string (uuid4), null) | yes | The ID of the subscription that granted this benefit. |
| `order_id` | anyOf(string (uuid4), null) | yes | The ID of the order that granted this benefit. |
| `customer_id` | string (uuid4) | yes | The ID of the customer concerned by this grant. |
| `member_id` | anyOf(string (uuid4), null) |  | The ID of the member concerned by this grant. |
| `benefit_id` | string (uuid4) | yes | The ID of the benefit concerned by this grant. |
| `error` | anyOf(`BenefitGrantError`, null) |  | The error information if the benefit grant failed with an unrecoverable error. |
| `customer` | `Customer` | yes |  |
| `member` | anyOf(`Member`, null) |  |  |
| `benefit` | `BenefitCustom` | yes |  |
| `properties` | `BenefitGrantCustomProperties` | yes |  |
| `previous_properties` | anyOf(`BenefitGrantCustomProperties`, null) |  |  |

## BenefitGrantDiscordProperties

| Field | Type | Required | Description |
|---|---|---|---|
| `account_id` | anyOf(string, null) |  |  |
| `guild_id` | string |  |  |
| `role_id` | string |  |  |
| `granted_account_id` | string |  |  |

## BenefitGrantDiscordWebhook

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the grant. |
| `granted_at` | anyOf(string (date-time), null) |  | The timestamp when the benefit was granted. If `None`, the benefit is not granted. |
| `is_granted` | boolean | yes | Whether the benefit is granted. |
| `revoked_at` | anyOf(string (date-time), null) |  | The timestamp when the benefit was revoked. If `None`, the benefit is not revoked. |
| `is_revoked` | boolean | yes | Whether the benefit is revoked. |
| `subscription_id` | anyOf(string (uuid4), null) | yes | The ID of the subscription that granted this benefit. |
| `order_id` | anyOf(string (uuid4), null) | yes | The ID of the order that granted this benefit. |
| `customer_id` | string (uuid4) | yes | The ID of the customer concerned by this grant. |
| `member_id` | anyOf(string (uuid4), null) |  | The ID of the member concerned by this grant. |
| `benefit_id` | string (uuid4) | yes | The ID of the benefit concerned by this grant. |
| `error` | anyOf(`BenefitGrantError`, null) |  | The error information if the benefit grant failed with an unrecoverable error. |
| `customer` | `Customer` | yes |  |
| `member` | anyOf(`Member`, null) |  |  |
| `benefit` | `BenefitDiscord` | yes |  |
| `properties` | `BenefitGrantDiscordProperties` | yes |  |
| `previous_properties` | anyOf(`BenefitGrantDiscordProperties`, null) |  |  |

## BenefitGrantDownloadablesProperties

| Field | Type | Required | Description |
|---|---|---|---|
| `files` | array of string |  |  |

## BenefitGrantDownloadablesWebhook

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the grant. |
| `granted_at` | anyOf(string (date-time), null) |  | The timestamp when the benefit was granted. If `None`, the benefit is not granted. |
| `is_granted` | boolean | yes | Whether the benefit is granted. |
| `revoked_at` | anyOf(string (date-time), null) |  | The timestamp when the benefit was revoked. If `None`, the benefit is not revoked. |
| `is_revoked` | boolean | yes | Whether the benefit is revoked. |
| `subscription_id` | anyOf(string (uuid4), null) | yes | The ID of the subscription that granted this benefit. |
| `order_id` | anyOf(string (uuid4), null) | yes | The ID of the order that granted this benefit. |
| `customer_id` | string (uuid4) | yes | The ID of the customer concerned by this grant. |
| `member_id` | anyOf(string (uuid4), null) |  | The ID of the member concerned by this grant. |
| `benefit_id` | string (uuid4) | yes | The ID of the benefit concerned by this grant. |
| `error` | anyOf(`BenefitGrantError`, null) |  | The error information if the benefit grant failed with an unrecoverable error. |
| `customer` | `Customer` | yes |  |
| `member` | anyOf(`Member`, null) |  |  |
| `benefit` | `BenefitDownloadables` | yes |  |
| `properties` | `BenefitGrantDownloadablesProperties` | yes |  |
| `previous_properties` | anyOf(`BenefitGrantDownloadablesProperties`, null) |  |  |

## BenefitGrantError

| Field | Type | Required | Description |
|---|---|---|---|
| `message` | string | yes |  |
| `type` | string | yes |  |
| `timestamp` | string | yes |  |

## BenefitGrantFeatureFlagProperties

Type: object

## BenefitGrantFeatureFlagWebhook

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the grant. |
| `granted_at` | anyOf(string (date-time), null) |  | The timestamp when the benefit was granted. If `None`, the benefit is not granted. |
| `is_granted` | boolean | yes | Whether the benefit is granted. |
| `revoked_at` | anyOf(string (date-time), null) |  | The timestamp when the benefit was revoked. If `None`, the benefit is not revoked. |
| `is_revoked` | boolean | yes | Whether the benefit is revoked. |
| `subscription_id` | anyOf(string (uuid4), null) | yes | The ID of the subscription that granted this benefit. |
| `order_id` | anyOf(string (uuid4), null) | yes | The ID of the order that granted this benefit. |
| `customer_id` | string (uuid4) | yes | The ID of the customer concerned by this grant. |
| `member_id` | anyOf(string (uuid4), null) |  | The ID of the member concerned by this grant. |
| `benefit_id` | string (uuid4) | yes | The ID of the benefit concerned by this grant. |
| `error` | anyOf(`BenefitGrantError`, null) |  | The error information if the benefit grant failed with an unrecoverable error. |
| `customer` | `Customer` | yes |  |
| `member` | anyOf(`Member`, null) |  |  |
| `benefit` | `BenefitFeatureFlag` | yes |  |
| `properties` | `BenefitGrantFeatureFlagProperties` | yes |  |
| `previous_properties` | anyOf(`BenefitGrantFeatureFlagProperties`, null) |  |  |

## BenefitGrantGitHubRepositoryProperties

| Field | Type | Required | Description |
|---|---|---|---|
| `account_id` | anyOf(string, null) |  |  |
| `repository_owner` | string |  |  |
| `repository_name` | string |  |  |
| `permission` | string enum: pull, triage, push, maintain, admin |  |  |
| `granted_account_id` | string |  |  |

## BenefitGrantGitHubRepositoryWebhook

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the grant. |
| `granted_at` | anyOf(string (date-time), null) |  | The timestamp when the benefit was granted. If `None`, the benefit is not granted. |
| `is_granted` | boolean | yes | Whether the benefit is granted. |
| `revoked_at` | anyOf(string (date-time), null) |  | The timestamp when the benefit was revoked. If `None`, the benefit is not revoked. |
| `is_revoked` | boolean | yes | Whether the benefit is revoked. |
| `subscription_id` | anyOf(string (uuid4), null) | yes | The ID of the subscription that granted this benefit. |
| `order_id` | anyOf(string (uuid4), null) | yes | The ID of the order that granted this benefit. |
| `customer_id` | string (uuid4) | yes | The ID of the customer concerned by this grant. |
| `member_id` | anyOf(string (uuid4), null) |  | The ID of the member concerned by this grant. |
| `benefit_id` | string (uuid4) | yes | The ID of the benefit concerned by this grant. |
| `error` | anyOf(`BenefitGrantError`, null) |  | The error information if the benefit grant failed with an unrecoverable error. |
| `customer` | `Customer` | yes |  |
| `member` | anyOf(`Member`, null) |  |  |
| `benefit` | `BenefitGitHubRepository` | yes |  |
| `properties` | `BenefitGrantGitHubRepositoryProperties` | yes |  |
| `previous_properties` | anyOf(`BenefitGrantGitHubRepositoryProperties`, null) |  |  |

## BenefitGrantLicenseKeysProperties

| Field | Type | Required | Description |
|---|---|---|---|
| `user_provided_key` | string |  |  |
| `license_key_id` | string |  |  |
| `display_key` | string |  |  |

## BenefitGrantLicenseKeysWebhook

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the grant. |
| `granted_at` | anyOf(string (date-time), null) |  | The timestamp when the benefit was granted. If `None`, the benefit is not granted. |
| `is_granted` | boolean | yes | Whether the benefit is granted. |
| `revoked_at` | anyOf(string (date-time), null) |  | The timestamp when the benefit was revoked. If `None`, the benefit is not revoked. |
| `is_revoked` | boolean | yes | Whether the benefit is revoked. |
| `subscription_id` | anyOf(string (uuid4), null) | yes | The ID of the subscription that granted this benefit. |
| `order_id` | anyOf(string (uuid4), null) | yes | The ID of the order that granted this benefit. |
| `customer_id` | string (uuid4) | yes | The ID of the customer concerned by this grant. |
| `member_id` | anyOf(string (uuid4), null) |  | The ID of the member concerned by this grant. |
| `benefit_id` | string (uuid4) | yes | The ID of the benefit concerned by this grant. |
| `error` | anyOf(`BenefitGrantError`, null) |  | The error information if the benefit grant failed with an unrecoverable error. |
| `customer` | `Customer` | yes |  |
| `member` | anyOf(`Member`, null) |  |  |
| `benefit` | `BenefitLicenseKeys` | yes |  |
| `properties` | `BenefitGrantLicenseKeysProperties` | yes |  |
| `previous_properties` | anyOf(`BenefitGrantLicenseKeysProperties`, null) |  |  |

## BenefitGrantMetadata

| Field | Type | Required | Description |
|---|---|---|---|
| `benefit_id` | string | yes |  |
| `benefit_grant_id` | string | yes |  |
| `benefit_type` | `BenefitType` | yes |  |
| `member_id` | string |  |  |

## BenefitGrantMeterCreditProperties

| Field | Type | Required | Description |
|---|---|---|---|
| `last_credited_meter_id` | string |  |  |
| `last_credited_units` | integer |  |  |
| `last_credited_at` | string |  |  |

## BenefitGrantMeterCreditWebhook

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the grant. |
| `granted_at` | anyOf(string (date-time), null) |  | The timestamp when the benefit was granted. If `None`, the benefit is not granted. |
| `is_granted` | boolean | yes | Whether the benefit is granted. |
| `revoked_at` | anyOf(string (date-time), null) |  | The timestamp when the benefit was revoked. If `None`, the benefit is not revoked. |
| `is_revoked` | boolean | yes | Whether the benefit is revoked. |
| `subscription_id` | anyOf(string (uuid4), null) | yes | The ID of the subscription that granted this benefit. |
| `order_id` | anyOf(string (uuid4), null) | yes | The ID of the order that granted this benefit. |
| `customer_id` | string (uuid4) | yes | The ID of the customer concerned by this grant. |
| `member_id` | anyOf(string (uuid4), null) |  | The ID of the member concerned by this grant. |
| `benefit_id` | string (uuid4) | yes | The ID of the benefit concerned by this grant. |
| `error` | anyOf(`BenefitGrantError`, null) |  | The error information if the benefit grant failed with an unrecoverable error. |
| `customer` | `Customer` | yes |  |
| `member` | anyOf(`Member`, null) |  |  |
| `benefit` | `BenefitMeterCredit` | yes |  |
| `properties` | `BenefitGrantMeterCreditProperties` | yes |  |
| `previous_properties` | anyOf(`BenefitGrantMeterCreditProperties`, null) |  |  |

## BenefitGrantSlackSharedChannelProperties

| Field | Type | Required | Description |
|---|---|---|---|
| `invited_email` | string |  |  |
| `channel_id` | string |  |  |
| `channel_name` | string |  |  |
| `invite_id` | string |  |  |
| `invite_url` | string |  |  |
| `connected_team_id` | string |  |  |

## BenefitGrantSlackSharedChannelWebhook

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the grant. |
| `granted_at` | anyOf(string (date-time), null) |  | The timestamp when the benefit was granted. If `None`, the benefit is not granted. |
| `is_granted` | boolean | yes | Whether the benefit is granted. |
| `revoked_at` | anyOf(string (date-time), null) |  | The timestamp when the benefit was revoked. If `None`, the benefit is not revoked. |
| `is_revoked` | boolean | yes | Whether the benefit is revoked. |
| `subscription_id` | anyOf(string (uuid4), null) | yes | The ID of the subscription that granted this benefit. |
| `order_id` | anyOf(string (uuid4), null) | yes | The ID of the order that granted this benefit. |
| `customer_id` | string (uuid4) | yes | The ID of the customer concerned by this grant. |
| `member_id` | anyOf(string (uuid4), null) |  | The ID of the member concerned by this grant. |
| `benefit_id` | string (uuid4) | yes | The ID of the benefit concerned by this grant. |
| `error` | anyOf(`BenefitGrantError`, null) |  | The error information if the benefit grant failed with an unrecoverable error. |
| `customer` | `Customer` | yes |  |
| `member` | anyOf(`Member`, null) |  |  |
| `benefit` | `BenefitSlackSharedChannel` | yes |  |
| `properties` | `BenefitGrantSlackSharedChannelProperties` | yes |  |
| `previous_properties` | anyOf(`BenefitGrantSlackSharedChannelProperties`, null) |  |  |

## BenefitGrantSortProperty

Type: string enum: created_at, -created_at, granted_at, -granted_at, revoked_at, -revoked_at

## BenefitGrantWebhook

Type: anyOf(`BenefitGrantDiscordWebhook`, `BenefitGrantCustomWebhook`, `BenefitGrantGitHubRepositoryWebhook`, `BenefitGrantDownloadablesWebhook`, `BenefitGrantLicenseKeysWebhook`, `BenefitGrantMeterCreditWebhook`, `BenefitGrantFeatureFlagWebhook`, `BenefitGrantSlackSharedChannelWebhook`)

## BenefitGrantedEvent

An event created by Polar when a benefit is granted to a customer.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `BenefitGrantMetadata` | yes |  |

## BenefitLicenseKeyActivationCreateProperties

| Field | Type | Required | Description |
|---|---|---|---|
| `limit` | integer | yes |  |
| `enable_customer_admin` | boolean | yes |  |

## BenefitLicenseKeyActivationProperties

| Field | Type | Required | Description |
|---|---|---|---|
| `limit` | integer | yes |  |
| `enable_customer_admin` | boolean | yes |  |

## BenefitLicenseKeyExpirationProperties

| Field | Type | Required | Description |
|---|---|---|---|
| `ttl` | integer | yes |  |
| `timeframe` | string enum: year, month, day | yes |  |

## BenefitLicenseKeys

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the benefit. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `type` | string | yes |  |
| `description` | string | yes | The description of the benefit. |
| `selectable` | boolean | yes | Whether the benefit is selectable when creating a product. |
| `deletable` | boolean | yes | Whether the benefit is deletable. |
| `is_deleted` | boolean | yes | Whether the benefit is deleted. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the benefit. |
| `metadata` | `MetadataOutputType` | yes |  |
| `visibility` | `BenefitVisibility` | yes | The visibility of the benefit in the customer portal. |
| `properties` | `BenefitLicenseKeysProperties` | yes |  |
| `visibility_configurable` | boolean | yes |  |

## BenefitLicenseKeysCreate

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `type` | string | yes |  |
| `description` | string | yes | The description of the benefit. Will be displayed on products having this benefit. |
| `organization_id` | anyOf(string (uuid4), null) |  | The ID of the organization owning the benefit. **Required unless you use an organization token.** |
| `visibility` | anyOf(`BenefitVisibility`, null) |  | The visibility of the benefit in the customer portal. |
| `properties` | `BenefitLicenseKeysCreateProperties` | yes |  |

## BenefitLicenseKeysCreateProperties

| Field | Type | Required | Description |
|---|---|---|---|
| `prefix` | anyOf(string, null) |  |  |
| `expires` | anyOf(`BenefitLicenseKeyExpirationProperties`, null) |  |  |
| `activations` | anyOf(`BenefitLicenseKeyActivationCreateProperties`, null) |  |  |
| `limit_usage` | anyOf(integer, null) |  |  |

## BenefitLicenseKeysProperties

| Field | Type | Required | Description |
|---|---|---|---|
| `prefix` | anyOf(string, null) | yes |  |
| `expires` | anyOf(`BenefitLicenseKeyExpirationProperties`, null) | yes |  |
| `activations` | anyOf(`BenefitLicenseKeyActivationProperties`, null) | yes |  |
| `limit_usage` | anyOf(integer, null) | yes |  |

## BenefitLicenseKeysPublic

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the benefit. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `type` | string | yes |  |
| `description` | string | yes | The description of the benefit. |
| `selectable` | boolean | yes | Whether the benefit is selectable when creating a product. |
| `deletable` | boolean | yes | Whether the benefit is deletable. |
| `is_deleted` | boolean | yes | Whether the benefit is deleted. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the benefit. |

## BenefitLicenseKeysSubscriber

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the benefit. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `type` | string | yes |  |
| `description` | string | yes | The description of the benefit. |
| `selectable` | boolean | yes | Whether the benefit is selectable when creating a product. |
| `deletable` | boolean | yes | Whether the benefit is deletable. |
| `is_deleted` | boolean | yes | Whether the benefit is deleted. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the benefit. |
| `organization` | `BenefitSubscriberOrganization` | yes |  |
| `properties` | `BenefitLicenseKeysSubscriberProperties` | yes |  |

## BenefitLicenseKeysSubscriberProperties

| Field | Type | Required | Description |
|---|---|---|---|
| `prefix` | anyOf(string, null) | yes |  |
| `expires` | anyOf(`BenefitLicenseKeyExpirationProperties`, null) | yes |  |
| `activations` | anyOf(`BenefitLicenseKeyActivationProperties`, null) | yes |  |
| `limit_usage` | anyOf(integer, null) | yes |  |

## BenefitLicenseKeysUpdate

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `description` | anyOf(string, null) |  | The description of the benefit. Will be displayed on products having this benefit. |
| `visibility` | anyOf(`BenefitVisibility`, null) |  | The visibility of the benefit in the customer portal. |
| `type` | string | yes |  |
| `properties` | anyOf(`BenefitLicenseKeysCreateProperties`, null) |  |  |

## BenefitMeterCredit

A benefit of type `meter_unit`.

Use it to grant a number of units on a specific meter.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the benefit. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `type` | string | yes |  |
| `description` | string | yes | The description of the benefit. |
| `selectable` | boolean | yes | Whether the benefit is selectable when creating a product. |
| `deletable` | boolean | yes | Whether the benefit is deletable. |
| `is_deleted` | boolean | yes | Whether the benefit is deleted. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the benefit. |
| `metadata` | `MetadataOutputType` | yes |  |
| `visibility` | `BenefitVisibility` | yes | The visibility of the benefit in the customer portal. |
| `properties` | `BenefitMeterCreditProperties` | yes |  |
| `visibility_configurable` | boolean | yes |  |

## BenefitMeterCreditCreate

Schema to create a benefit of type `meter_unit`.

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `type` | string | yes |  |
| `description` | string | yes | The description of the benefit. Will be displayed on products having this benefit. |
| `organization_id` | anyOf(string (uuid4), null) |  | The ID of the organization owning the benefit. **Required unless you use an organization token.** |
| `visibility` | anyOf(`BenefitVisibility`, null) |  | The visibility of the benefit in the customer portal. |
| `properties` | `BenefitMeterCreditCreateProperties` | yes |  |

## BenefitMeterCreditCreateProperties

Properties for creating a benefit of type `meter_unit`.

| Field | Type | Required | Description |
|---|---|---|---|
| `units` | integer | yes |  |
| `rollover` | boolean | yes |  |
| `meter_id` | string (uuid4) | yes |  |

## BenefitMeterCreditProperties

Properties for a benefit of type `meter_unit`.

| Field | Type | Required | Description |
|---|---|---|---|
| `units` | integer | yes |  |
| `rollover` | boolean | yes |  |
| `meter_id` | string (uuid4) | yes |  |

## BenefitMeterCreditPublic

A benefit of type `meter_credit`.

Grants a number of units on a specific meter.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the benefit. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `type` | string | yes |  |
| `description` | string | yes | The description of the benefit. |
| `selectable` | boolean | yes | Whether the benefit is selectable when creating a product. |
| `deletable` | boolean | yes | Whether the benefit is deletable. |
| `is_deleted` | boolean | yes | Whether the benefit is deleted. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the benefit. |
| `properties` | `BenefitMeterCreditPublicProperties` | yes |  |

## BenefitMeterCreditPublicProperties

Properties for a benefit of type `meter_credit`.

| Field | Type | Required | Description |
|---|---|---|---|
| `units` | integer | yes |  |
| `meter_id` | string (uuid4) | yes |  |

## BenefitMeterCreditSubscriber

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the benefit. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `type` | string | yes |  |
| `description` | string | yes | The description of the benefit. |
| `selectable` | boolean | yes | Whether the benefit is selectable when creating a product. |
| `deletable` | boolean | yes | Whether the benefit is deletable. |
| `is_deleted` | boolean | yes | Whether the benefit is deleted. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the benefit. |
| `organization` | `BenefitSubscriberOrganization` | yes |  |
| `properties` | `BenefitMeterCreditSubscriberProperties` | yes |  |

## BenefitMeterCreditSubscriberProperties

Properties available to subscribers for a benefit of type `meter_unit`.

| Field | Type | Required | Description |
|---|---|---|---|
| `units` | integer | yes |  |
| `rollover` | boolean | yes |  |
| `meter_id` | string (uuid4) | yes |  |

## BenefitMeterCreditUpdate

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `description` | anyOf(string, null) |  | The description of the benefit. Will be displayed on products having this benefit. |
| `visibility` | anyOf(`BenefitVisibility`, null) |  | The visibility of the benefit in the customer portal. |
| `type` | string | yes |  |
| `properties` | anyOf(`BenefitMeterCreditCreateProperties`, null) |  |  |

## BenefitPublic

Type: oneOf(`BenefitCustomPublic`, `BenefitDiscordPublic`, `BenefitGitHubRepositoryPublic`, `BenefitDownloadablesPublic`, `BenefitLicenseKeysPublic`, `BenefitFeatureFlagPublic`, `BenefitSlackSharedChannelPublic`, `BenefitMeterCreditPublic`)

## BenefitRevokedEvent

An event created by Polar when a benefit is revoked from a customer.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `BenefitGrantMetadata` | yes |  |

## BenefitSlackSharedChannel

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the benefit. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `type` | string | yes |  |
| `description` | string | yes | The description of the benefit. |
| `selectable` | boolean | yes | Whether the benefit is selectable when creating a product. |
| `deletable` | boolean | yes | Whether the benefit is deletable. |
| `is_deleted` | boolean | yes | Whether the benefit is deleted. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the benefit. |
| `metadata` | `MetadataOutputType` | yes |  |
| `visibility` | `BenefitVisibility` | yes | The visibility of the benefit in the customer portal. |
| `properties` | `BenefitSlackSharedChannelProperties` | yes |  |
| `visibility_configurable` | boolean | yes |  |

## BenefitSlackSharedChannelCreate

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `type` | string | yes |  |
| `description` | string | yes | The description of the benefit. Will be displayed on products having this benefit. |
| `organization_id` | anyOf(string (uuid4), null) |  | The ID of the organization owning the benefit. **Required unless you use an organization token.** |
| `visibility` | anyOf(`BenefitVisibility`, null) |  | The visibility of the benefit in the customer portal. |
| `properties` | `BenefitSlackSharedChannelCreateProperties` | yes |  |

## BenefitSlackSharedChannelCreateProperties

| Field | Type | Required | Description |
|---|---|---|---|
| `slack_integration_id` | string (uuid4) | yes | Polar Slack integration to use for this benefit. |
| `channel_name_template` | string | yes |  |
| `private` | boolean |  |  |
| `welcome_message` | anyOf(string, null) |  |  |
| `archive_on_revoke` | boolean |  |  |
| `team_invitees` | array of string |  |  |

## BenefitSlackSharedChannelProperties

| Field | Type | Required | Description |
|---|---|---|---|
| `slack_integration_id` | string (uuid4) | yes | Polar Slack integration linked to this benefit. |
| `channel_name_template` | string | yes | Template for the channel name. Supports placeholders: {customer_name}, {customer_email_local}, and {metadata.<key>} for any value stored in customer user metadata. |
| `private` | boolean |  | Create the channel as private (recommended). |
| `welcome_message` | anyOf(string, null) |  | Optional message posted to the channel right after creation. |
| `archive_on_revoke` | boolean |  | Archive the channel when the benefit is revoked. |
| `team_invitees` | array of string |  | Slack user IDs from the merchant workspace to invite to every channel created for this benefit. |

## BenefitSlackSharedChannelPublic

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the benefit. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `type` | string | yes |  |
| `description` | string | yes | The description of the benefit. |
| `selectable` | boolean | yes | Whether the benefit is selectable when creating a product. |
| `deletable` | boolean | yes | Whether the benefit is deletable. |
| `is_deleted` | boolean | yes | Whether the benefit is deleted. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the benefit. |

## BenefitSlackSharedChannelSubscriber

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the benefit. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `type` | string | yes |  |
| `description` | string | yes | The description of the benefit. |
| `selectable` | boolean | yes | Whether the benefit is selectable when creating a product. |
| `deletable` | boolean | yes | Whether the benefit is deletable. |
| `is_deleted` | boolean | yes | Whether the benefit is deleted. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the benefit. |
| `organization` | `BenefitSubscriberOrganization` | yes |  |
| `properties` | `BenefitSlackSharedChannelSubscriberProperties` | yes |  |

## BenefitSlackSharedChannelSubscriberProperties

Type: object

## BenefitSlackSharedChannelUpdate

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `description` | anyOf(string, null) |  | The description of the benefit. Will be displayed on products having this benefit. |
| `type` | string | yes |  |
| `properties` | anyOf(`BenefitSlackSharedChannelCreateProperties`, null) |  |  |

## BenefitSortProperty

Type: string enum: created_at, -created_at, description, -description, type, -type, user_order, -user_order

## BenefitSubscriberOrganization

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `name` | string | yes | Organization name shown in checkout, customer portal, emails etc. |
| `slug` | string | yes | Unique organization slug in checkout, customer portal and credit card statements. |
| `avatar_url` | anyOf(string, null) | yes | Avatar URL shown in checkout, customer portal, emails etc. |
| `proration_behavior` | `SubscriptionProrationBehavior` | yes | Proration behavior applied when customer updates their subscription from the portal. |
| `allow_customer_updates` | boolean | yes | Whether customers can update their subscriptions from the customer portal. |

## BenefitType

Type: string enum: custom, discord, github_repository, downloadables, license_keys, meter_credit, feature_flag, slack_shared_channel

## BenefitUpdatedEvent

An event created by Polar when a benefit is updated.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `BenefitGrantMetadata` | yes |  |

## BenefitVisibility

Type: string enum: draft, private, public

## BillingAddressFieldMode

Type: string enum: required, optional, disabled

## CannotCreateOrganizationError

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## CardPayment

Schema of a payment with a card payment method.

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `processor` | `PaymentProcessor` | yes | The payment processor. |
| `status` | `PaymentStatus` | yes | The payment status. |
| `amount` | integer | yes | The payment amount in cents. |
| `currency` | string | yes | The payment currency |
| `method` | string | yes | The payment method used. |
| `trigger` | anyOf(`PaymentTrigger`, null) | yes | What initiated this payment attempt, e.g. initial purchase, subscription renewal, or an automated dunning retry. |
| `decline_reason` | anyOf(string, null) | yes | Error code, if the payment was declined. |
| `decline_message` | anyOf(string, null) | yes | Human-readable error message, if the payment was declined. |
| `organization_id` | string (uuid4) | yes | The ID of the organization that owns the payment. |
| `checkout_id` | anyOf(string (uuid4), null) | yes | The ID of the checkout session associated with this payment. |
| `order_id` | anyOf(string (uuid4), null) | yes | The ID of the order associated with this payment. |
| `processor_metadata` | object |  | Additional metadata from the payment processor for internal use. |
| `method_metadata` | `CardPaymentMetadata` | yes | Additional metadata for the card payment method. |

## CardPaymentMetadata

Additional metadata for a card payment method.

| Field | Type | Required | Description |
|---|---|---|---|
| `brand` | string | yes | The brand of the card used for the payment. |
| `last4` | string | yes | The last 4 digits of the card number. |

## Checkout

Checkout session data retrieved using an access token.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `custom_field_data` | object |  | Key-value object storing custom field values. |
| `payment_processor` | `PaymentProcessor` | yes | Payment processor used. |
| `status` | `CheckoutStatus` | yes | Status of the checkout session. - Open: the checkout session was opened. - Expired: the checkout session was expired and is no more accessible. - Confirmed: the user on the checkout session clicked Pay. This is not indicative of the payment's success status. - Failed: the checkout definitely failed for technical reasons and cannot be retried. In most cases, this state is never reached. - Succeeded: the payment on the checkout was performed successfully. |
| `client_secret` | string | yes | Client secret used to update and complete the checkout session from the client. |
| `url` | string | yes | URL where the customer can access the checkout session. |
| `expires_at` | string (date-time) | yes | Expiration date and time of the checkout session. |
| `success_url` | string | yes | URL where the customer will be redirected after a successful payment. |
| `return_url` | anyOf(string, null) | yes | When set, a back button will be shown in the checkout to return to this URL. |
| `embed_origin` | anyOf(string, null) | yes | When checkout is embedded, represents the Origin of the page embedding the checkout. Used as a security measure to send messages only to the embedding page. |
| `amount` | integer | yes | Amount in cents, before discounts and taxes. |
| `seats` | anyOf(integer, null) |  | Predefined number of seats (works with seat-based pricing only) |
| `min_seats` | anyOf(integer, null) |  | Minimum number of seats (works with seat-based pricing only) |
| `max_seats` | anyOf(integer, null) |  | Maximum number of seats (works with seat-based pricing only) |
| `units` | anyOf(integer, null) | yes | Predefined number of units (works with unit-based pricing only) |
| `min_units` | anyOf(integer, null) | yes | Minimum number of units (works with unit-based pricing only) |
| `max_units` | anyOf(integer, null) | yes | Maximum number of units (works with unit-based pricing only) |
| `discount_amount` | integer | yes | Discount amount in cents. |
| `net_amount` | integer | yes | Amount in cents, after discounts but before taxes. |
| `tax_amount` | anyOf(integer, null) | yes | Sales tax amount in cents. If `null`, it means there is no enough information yet to calculate it. |
| `tax_behavior` | anyOf(`TaxBehavior`, null) | yes | Tax behavior of the checkout. `inclusive` means the price includes tax, `exclusive` means tax is added on top. If `null`, tax is not yet calculated. |
| `total_amount` | integer | yes | Amount in cents, after discounts and taxes. |
| `currency` | string | yes | Currency code of the checkout session. |
| `allow_trial` | anyOf(boolean, null) | yes | Whether to enable the trial period for the checkout session. If `false`, the trial period will be disabled, even if the selected product has a trial configured. |
| `active_trial_interval` | anyOf(`TrialInterval`, null) | yes | Interval unit of the trial period, if any. This value is either set from the checkout, if `trial_interval` is set, or from the selected product. |
| `active_trial_interval_count` | anyOf(integer, null) | yes | Number of interval units of the trial period, if any. This value is either set from the checkout, if `trial_interval_count` is set, or from the selected product. |
| `trial_end` | anyOf(string (date-time), null) | yes | End date and time of the trial period, if any. |
| `organization_id` | string (uuid4) | yes | ID of the organization owning the checkout session. |
| `product_id` | anyOf(string (uuid4), null) | yes | ID of the product to checkout. |
| `product_price_id` | anyOf(string (uuid4), null) | yes | ID of the product price to checkout. |
| `discount_id` | anyOf(string (uuid4), null) | yes | ID of the discount applied to the checkout. |
| `allow_discount_codes` | boolean | yes | Whether to allow the customer to apply discount codes. If you apply a discount through `discount_id`, it'll still be applied, but the customer won't be able to change it. |
| `require_billing_address` | boolean | yes | Whether to require the customer to fill their full billing address, instead of just the country. Customers in the US will always be required to fill their full address, regardless of this setting. If you preset the billing address, this setting will be automatically set to `true`. |
| `is_discount_applicable` | boolean | yes | Whether the discount is applicable to the checkout. Typically, free and custom prices are not discountable. |
| `is_free_product_price` | boolean | yes | Whether the product price is free, regardless of discounts. |
| `is_payment_required` | boolean | yes | Whether the checkout requires payment, e.g. in case of free products or discounts that cover the total amount. |
| `is_payment_setup_required` | boolean | yes | Whether the checkout requires setting up a payment method, regardless of the amount, e.g. subscriptions that have first free cycles. |
| `is_payment_form_required` | boolean | yes | Whether the checkout requires a payment form, whether because of a payment or payment method setup. |
| `customer_id` | anyOf(string (uuid4), null) | yes |  |
| `is_business_customer` | boolean | yes | Whether the customer is a business or an individual. If `true`, the customer will be required to fill their full billing address and billing name. |
| `customer_name` | anyOf(string, null) | yes | Name of the customer. |
| `customer_email` | anyOf(string, null) | yes | Email address of the customer. |
| `customer_ip_address` | anyOf(string (ipvanyaddress), null) | yes |  |
| `customer_billing_name` | anyOf(string, null) | yes |  |
| `customer_billing_address` | anyOf(`Address`, null) | yes |  |
| `customer_tax_id` | anyOf(string, null) | yes |  |
| `locale` | anyOf(string, null) |  |  |
| `payment_method_type` | anyOf(string, null) | yes | Payment method type selected by the customer in the checkout form, e.g. `card`, `apple_pay` or `upi`. |
| `payment_processor_metadata` | object | yes |  |
| `billing_address_fields` | `CheckoutBillingAddressFields` | yes | Determine which billing address fields should be disabled, optional or required in the checkout form. |
| `trial_interval` | anyOf(`TrialInterval`, null) | yes | The interval unit for the trial period. |
| `trial_interval_count` | anyOf(integer, null) | yes | The number of interval units for the trial period. |
| `metadata` | `MetadataOutputType` | yes |  |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system. If a matching customer exists on Polar, the resulting order will be linked to this customer. Otherwise, a new customer will be created with this external ID set. |
| `products` | array of `CheckoutProduct` | yes | List of products available to select. |
| `product` | anyOf(`CheckoutProduct`, null) | yes | Product selected to checkout. |
| `product_price` | anyOf(oneOf(`LegacyRecurringProductPrice`, `ProductPrice`), null) | yes | Price of the selected product. |
| `prices` | anyOf(object, null) | yes | Mapping of product IDs to their list of prices. |
| `discount` | anyOf(oneOf(`CheckoutDiscountFixedOnceForeverDuration`, `CheckoutDiscountFixedRepeatDuration`, `CheckoutDiscountPercentageOnceForeverDuration`, `CheckoutDiscountPercentageRepeatDuration`), null) | yes |  |
| `subscription_id` | anyOf(string (uuid4), null) | yes |  |
| `attached_custom_fields` | anyOf(array of `AttachedCustomField`, null) | yes |  |
| `customer_metadata` | object | yes |  |

## CheckoutBillingAddressFields

| Field | Type | Required | Description |
|---|---|---|---|
| `country` | `BillingAddressFieldMode` | yes |  |
| `state` | `BillingAddressFieldMode` | yes |  |
| `city` | `BillingAddressFieldMode` | yes |  |
| `postal_code` | `BillingAddressFieldMode` | yes |  |
| `line1` | `BillingAddressFieldMode` | yes |  |
| `line2` | `BillingAddressFieldMode` | yes |  |

## CheckoutConfirmStripe

Confirm a checkout session using a Stripe confirmation token.

| Field | Type | Required | Description |
|---|---|---|---|
| `custom_field_data` | object |  | Key-value object storing custom field values. |
| `product_id` | anyOf(string (uuid4), null) |  | ID of the product to checkout. Must be present in the checkout's product list. |
| `amount` | anyOf(integer, null) |  |  |
| `seats` | anyOf(integer, null) |  | Number of seats for seat-based pricing. |
| `units` | anyOf(integer, null) |  | Number of units for unit-based pricing. |
| `is_business_customer` | anyOf(boolean, null) |  |  |
| `customer_name` | anyOf(string, null) |  |  |
| `customer_email` | anyOf(string (email), null) |  |  |
| `customer_billing_name` | anyOf(string, null) |  |  |
| `customer_billing_address` | anyOf(`AddressInput`, null) |  |  |
| `customer_tax_id` | anyOf(string, null) |  |  |
| `locale` | anyOf(string, null) |  |  |
| `payment_method_type` | anyOf(string, null) |  | Payment method type selected by the customer in the checkout form, e.g. `card`, `apple_pay` or `upi`. |
| `discount_code` | anyOf(string, null) |  | Discount code to apply to the checkout. |
| `allow_trial` | anyOf(boolean, null) |  | Disable the trial period for the checkout session. It's mainly useful when the trial is blocked because the customer already redeemed one. |
| `confirmation_token_id` | anyOf(string, null) |  | ID of the Stripe confirmation token. Required for fixed prices and custom prices. |
| `product_price_id` | anyOf(string (uuid4), null) |  | ID of the product price to checkout. Must correspond to a price present in the checkout's product list. |

## CheckoutCreate

Type: `CheckoutProductsCreate`

## CheckoutCreatedEvent

An event created by Polar when a checkout is created.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `CheckoutCreatedMetadata` | yes |  |

## CheckoutCreatedMetadata

| Field | Type | Required | Description |
|---|---|---|---|
| `checkout_id` | string | yes |  |
| `checkout_status` | string | yes |  |
| `product_id` | string |  |  |

## CheckoutDiscountFixedOnceForeverDuration

Schema for a fixed amount discount that is applied once or forever.

| Field | Type | Required | Description |
|---|---|---|---|
| `duration` | `DiscountDuration` | yes |  |
| `type` | `DiscountType` | yes |  |
| `amount` | integer | yes |  |
| `currency` | string | yes |  |
| `amounts` | object | yes | Map of currency to fixed amount to discount from the total. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `name` | string | yes |  |
| `code` | anyOf(string, null) | yes |  |

## CheckoutDiscountFixedRepeatDuration

Schema for a fixed amount discount that is applied on every invoice
for a certain number of months.

| Field | Type | Required | Description |
|---|---|---|---|
| `duration` | `DiscountDuration` | yes |  |
| `duration_in_months` | integer | yes |  |
| `type` | `DiscountType` | yes |  |
| `amount` | integer | yes |  |
| `currency` | string | yes |  |
| `amounts` | object | yes | Map of currency to fixed amount to discount from the total. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `name` | string | yes |  |
| `code` | anyOf(string, null) | yes |  |

## CheckoutDiscountPercentageOnceForeverDuration

Schema for a percentage discount that is applied once or forever.

| Field | Type | Required | Description |
|---|---|---|---|
| `duration` | `DiscountDuration` | yes |  |
| `type` | `DiscountType` | yes |  |
| `basis_points` | integer | yes | Discount percentage in basis points. A basis point is 1/100th of a percent. For example, 1000 basis points equals a 10% discount. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `name` | string | yes |  |
| `code` | anyOf(string, null) | yes |  |

## CheckoutDiscountPercentageRepeatDuration

Schema for a percentage discount that is applied on every invoice
for a certain number of months.

| Field | Type | Required | Description |
|---|---|---|---|
| `duration` | `DiscountDuration` | yes |  |
| `duration_in_months` | integer | yes |  |
| `type` | `DiscountType` | yes |  |
| `basis_points` | integer | yes | Discount percentage in basis points. A basis point is 1/100th of a percent. For example, 1000 basis points equals a 10% discount. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `name` | string | yes |  |
| `code` | anyOf(string, null) | yes |  |

## CheckoutForbiddenError

Type: anyOf(`AlreadyActiveSubscriptionError`, `NotOpenCheckout`, `NotPermitted`, `PaymentNotReady`, `TrialAlreadyRedeemed`, `DiscountRedemptionLimitReached`)

## CheckoutLink

Checkout link data.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `trial_interval` | anyOf(`TrialInterval`, null) | yes | The interval unit for the trial period. |
| `trial_interval_count` | anyOf(integer, null) | yes | The number of interval units for the trial period. |
| `metadata` | `MetadataOutputType` | yes |  |
| `payment_processor` | `PaymentProcessor` | yes | Payment processor used. |
| `client_secret` | string | yes | Client secret used to access the checkout link. |
| `success_url` | anyOf(string, null) | yes | URL where the customer will be redirected after a successful payment. |
| `return_url` | anyOf(string, null) | yes | When set, a back button will be shown in the checkout to return to this URL. |
| `label` | anyOf(string, null) | yes | Optional label to distinguish links internally |
| `allow_discount_codes` | boolean | yes | Whether to allow the customer to apply discount codes. If you apply a discount through `discount_id`, it'll still be applied, but the customer won't be able to change it. |
| `require_billing_address` | boolean | yes | Whether to require the customer to fill their full billing address, instead of just the country. Customers in the US will always be required to fill their full address, regardless of this setting. |
| `discount_id` | anyOf(string (uuid4), null) | yes | ID of the discount to apply to the checkout. If the discount is not applicable anymore when opening the checkout link, it'll be ignored. |
| `seats` | anyOf(integer, null) | yes | Preconfigured number of seats for seat-based pricing. When set, checkout sessions created from this link are locked to this number of seats and the customer won't be able to change it. All products on the link must use seat-based pricing and allow this number of seats. If the products no longer accommodate this value when the link is opened, it'll be ignored. |
| `units` | anyOf(integer, null) | yes | Preconfigured number of units for unit-based pricing. When set, checkout sessions created from this link are locked to this number of units and the customer won't be able to change it. All products on the link must use unit-based pricing and allow this number of units. If the products no longer accommodate this value when the link is opened, it'll be ignored. |
| `organization_id` | string (uuid4) | yes | The organization ID. |
| `products` | array of `CheckoutLinkProduct` | yes |  |
| `discount` | anyOf(oneOf(`DiscountFixedOnceForeverDurationBase`, `DiscountFixedRepeatDurationBase`, `DiscountPercentageOnceForeverDurationBase`, `DiscountPercentageRepeatDurationBase`), null) | yes |  |
| `url` | string | yes |  |

## CheckoutLinkCreate

Type: anyOf(`CheckoutLinkCreateProductPrice`, `CheckoutLinkCreateProduct`, `CheckoutLinkCreateProducts`)

## CheckoutLinkCreateProduct

Schema to create a new checkout link from a a single product.

**Deprecated**: Use `CheckoutLinkCreateProducts` instead.

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `trial_interval` | anyOf(`TrialInterval`, null) |  | The interval unit for the trial period. |
| `trial_interval_count` | anyOf(integer, null) |  | The number of interval units for the trial period. |
| `payment_processor` | string | yes | Payment processor to use. Currently only Stripe is supported. |
| `label` | anyOf(string, null) |  | Optional label to distinguish links internally |
| `allow_discount_codes` | boolean |  | Whether to allow the customer to apply discount codes. If you apply a discount through `discount_id`, it'll still be applied, but the customer won't be able to change it. |
| `require_billing_address` | boolean |  | Whether to require the customer to fill their full billing address, instead of just the country. Customers in the US will always be required to fill their full address, regardless of this setting. |
| `discount_id` | anyOf(string (uuid4), null) |  | ID of the discount to apply to the checkout. If the discount is not applicable anymore when opening the checkout link, it'll be ignored. |
| `seats` | anyOf(integer, null) |  | Preconfigured number of seats for seat-based pricing. When set, checkout sessions created from this link are locked to this number of seats and the customer won't be able to change it. All products on the link must use seat-based pricing and allow this number of seats. If the products no longer accommodate this value when the link is opened, it'll be ignored. |
| `units` | anyOf(integer, null) |  | Preconfigured number of units for unit-based pricing. When set, checkout sessions created from this link are locked to this number of units and the customer won't be able to change it. All products on the link must use unit-based pricing and allow this number of units. If the products no longer accommodate this value when the link is opened, it'll be ignored. |
| `success_url` | anyOf(string (uri), null) |  | URL where the customer will be redirected after a successful payment.You can add the `checkout_id={CHECKOUT_ID}` query parameter to retrieve the checkout session id. |
| `return_url` | anyOf(string (uri), null) |  | When set, a back button will be shown in the checkout to return to this URL. |
| `product_id` | string (uuid4) | yes |  |

## CheckoutLinkCreateProductPrice

Schema to create a new checkout link from a a single product price.

**Deprecated**: Use `CheckoutLinkCreateProducts` instead.

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `trial_interval` | anyOf(`TrialInterval`, null) |  | The interval unit for the trial period. |
| `trial_interval_count` | anyOf(integer, null) |  | The number of interval units for the trial period. |
| `payment_processor` | string | yes | Payment processor to use. Currently only Stripe is supported. |
| `label` | anyOf(string, null) |  | Optional label to distinguish links internally |
| `allow_discount_codes` | boolean |  | Whether to allow the customer to apply discount codes. If you apply a discount through `discount_id`, it'll still be applied, but the customer won't be able to change it. |
| `require_billing_address` | boolean |  | Whether to require the customer to fill their full billing address, instead of just the country. Customers in the US will always be required to fill their full address, regardless of this setting. |
| `discount_id` | anyOf(string (uuid4), null) |  | ID of the discount to apply to the checkout. If the discount is not applicable anymore when opening the checkout link, it'll be ignored. |
| `seats` | anyOf(integer, null) |  | Preconfigured number of seats for seat-based pricing. When set, checkout sessions created from this link are locked to this number of seats and the customer won't be able to change it. All products on the link must use seat-based pricing and allow this number of seats. If the products no longer accommodate this value when the link is opened, it'll be ignored. |
| `units` | anyOf(integer, null) |  | Preconfigured number of units for unit-based pricing. When set, checkout sessions created from this link are locked to this number of units and the customer won't be able to change it. All products on the link must use unit-based pricing and allow this number of units. If the products no longer accommodate this value when the link is opened, it'll be ignored. |
| `success_url` | anyOf(string (uri), null) |  | URL where the customer will be redirected after a successful payment.You can add the `checkout_id={CHECKOUT_ID}` query parameter to retrieve the checkout session id. |
| `return_url` | anyOf(string (uri), null) |  | When set, a back button will be shown in the checkout to return to this URL. |
| `product_price_id` | string (uuid4) | yes |  |

## CheckoutLinkCreateProducts

Schema to create a new checkout link.

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `trial_interval` | anyOf(`TrialInterval`, null) |  | The interval unit for the trial period. |
| `trial_interval_count` | anyOf(integer, null) |  | The number of interval units for the trial period. |
| `payment_processor` | string | yes | Payment processor to use. Currently only Stripe is supported. |
| `label` | anyOf(string, null) |  | Optional label to distinguish links internally |
| `allow_discount_codes` | boolean |  | Whether to allow the customer to apply discount codes. If you apply a discount through `discount_id`, it'll still be applied, but the customer won't be able to change it. |
| `require_billing_address` | boolean |  | Whether to require the customer to fill their full billing address, instead of just the country. Customers in the US will always be required to fill their full address, regardless of this setting. |
| `discount_id` | anyOf(string (uuid4), null) |  | ID of the discount to apply to the checkout. If the discount is not applicable anymore when opening the checkout link, it'll be ignored. |
| `seats` | anyOf(integer, null) |  | Preconfigured number of seats for seat-based pricing. When set, checkout sessions created from this link are locked to this number of seats and the customer won't be able to change it. All products on the link must use seat-based pricing and allow this number of seats. If the products no longer accommodate this value when the link is opened, it'll be ignored. |
| `units` | anyOf(integer, null) |  | Preconfigured number of units for unit-based pricing. When set, checkout sessions created from this link are locked to this number of units and the customer won't be able to change it. All products on the link must use unit-based pricing and allow this number of units. If the products no longer accommodate this value when the link is opened, it'll be ignored. |
| `success_url` | anyOf(string (uri), null) |  | URL where the customer will be redirected after a successful payment.You can add the `checkout_id={CHECKOUT_ID}` query parameter to retrieve the checkout session id. |
| `return_url` | anyOf(string (uri), null) |  | When set, a back button will be shown in the checkout to return to this URL. |
| `products` | array of string (uuid4) | yes | List of products that will be available to select at checkout. |

## CheckoutLinkProduct

Product data for a checkout link.

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | `MetadataOutputType` | yes |  |
| `id` | string (uuid4) | yes | The ID of the object. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `trial_interval` | anyOf(`TrialInterval`, null) | yes | The interval unit for the trial period. |
| `trial_interval_count` | anyOf(integer, null) | yes | The number of interval units for the trial period. |
| `name` | string | yes | The name of the product. |
| `description` | anyOf(string, null) | yes | The description of the product. |
| `visibility` | `ProductVisibility` | yes | The visibility of the product. |
| `recurring_interval` | anyOf(`RecurringInterval`, null) | yes | The recurring interval of the product. If `None`, the product is a one-time purchase. |
| `recurring_interval_count` | anyOf(integer, null) | yes | Number of interval units of the subscription. If this is set to 1 the charge will happen every interval (e.g. every month), if set to 2 it will be every other month, and so on. None for one-time products. |
| `meter_interval` | anyOf(`RecurringInterval`, null) | yes | The meter cycle of the product, independent of the billing interval. If `None`, metered concerns follow the billing interval. |
| `meter_interval_count` | anyOf(integer, null) | yes | Number of meter interval units. None when no meter cycle is set. |
| `is_recurring` | boolean | yes | Whether the product is a subscription. |
| `is_archived` | boolean | yes | Whether the product is archived and no longer available. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the product. |
| `prices` | array of oneOf(`LegacyRecurringProductPrice`, `ProductPrice`) | yes | List of prices for this product. |
| `benefits` | array of `BenefitPublic` | yes | List of benefits granted by the product. |
| `medias` | array of `ProductMediaFileRead` | yes | List of medias associated to the product. |

## CheckoutLinkSortProperty

Type: string enum: created_at, -created_at, label, -label, success_url, -success_url, allow_discount_codes, -allow_discount_codes

## CheckoutLinkUpdate

Schema to update an existing checkout link.

| Field | Type | Required | Description |
|---|---|---|---|
| `trial_interval` | anyOf(`TrialInterval`, null) |  | The interval unit for the trial period. |
| `trial_interval_count` | anyOf(integer, null) |  | The number of interval units for the trial period. |
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `products` | anyOf(array of string (uuid4), null) |  | List of products that will be available to select at checkout. |
| `label` | anyOf(string, null) |  |  |
| `allow_discount_codes` | anyOf(boolean, null) |  | Whether to allow the customer to apply discount codes. If you apply a discount through `discount_id`, it'll still be applied, but the customer won't be able to change it. |
| `require_billing_address` | anyOf(boolean, null) |  | Whether to require the customer to fill their full billing address, instead of just the country. Customers in the US will always be required to fill their full address, regardless of this setting. |
| `discount_id` | anyOf(string (uuid4), null) |  | ID of the discount to apply to the checkout. If the discount is not applicable anymore when opening the checkout link, it'll be ignored. |
| `seats` | anyOf(integer, null) |  | Preconfigured number of seats for seat-based pricing. When set, checkout sessions created from this link are locked to this number of seats and the customer won't be able to change it. All products on the link must use seat-based pricing and allow this number of seats. If the products no longer accommodate this value when the link is opened, it'll be ignored. |
| `units` | anyOf(integer, null) |  | Preconfigured number of units for unit-based pricing. When set, checkout sessions created from this link are locked to this number of units and the customer won't be able to change it. All products on the link must use unit-based pricing and allow this number of units. If the products no longer accommodate this value when the link is opened, it'll be ignored. |
| `success_url` | anyOf(string (uri), null) |  | URL where the customer will be redirected after a successful payment.You can add the `checkout_id={CHECKOUT_ID}` query parameter to retrieve the checkout session id. |
| `return_url` | anyOf(string (uri), null) |  | When set, a back button will be shown in the checkout to return to this URL. |

## CheckoutLocked

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## CheckoutOrganization

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `name` | string | yes | Organization name shown in checkout, customer portal, emails etc. |
| `slug` | string | yes | Unique organization slug in checkout, customer portal and credit card statements. |
| `avatar_url` | anyOf(string, null) | yes | Avatar URL shown in checkout, customer portal, emails etc. |
| `proration_behavior` | `SubscriptionProrationBehavior` | yes | Proration behavior applied when customer updates their subscription from the portal. |
| `allow_customer_updates` | boolean | yes | Whether customers can update their subscriptions from the customer portal. |

## CheckoutPriceCreate

Create a new checkout session from a product price.

**Deprecated**: Use `CheckoutProductsCreate` instead.

Metadata set on the checkout will be copied
to the resulting order and/or subscription.

| Field | Type | Required | Description |
|---|---|---|---|
| `trial_interval` | anyOf(`TrialInterval`, null) |  | The interval unit for the trial period. |
| `trial_interval_count` | anyOf(integer, null) |  | The number of interval units for the trial period. |
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `custom_field_data` | object |  | Key-value object storing custom field values. |
| `discount_id` | anyOf(string (uuid4), null) |  | ID of the discount to apply to the checkout. |
| `allow_discount_codes` | boolean |  | Whether to allow the customer to apply discount codes. If you apply a discount through `discount_id`, it'll still be applied, but the customer won't be able to change it. |
| `require_billing_address` | boolean |  | Whether to require the customer to fill their full billing address, instead of just the country. Customers in the US will always be required to fill their full address, regardless of this setting. If you preset the billing address, this setting will be automatically set to `true`. |
| `amount` | anyOf(integer, null) |  |  |
| `seats` | anyOf(integer, null) |  | Predefined number of seats (works with seat-based pricing only) |
| `min_seats` | anyOf(integer, null) |  | Minimum number of seats (works with seat-based pricing only) |
| `max_seats` | anyOf(integer, null) |  | Maximum number of seats (works with seat-based pricing only) |
| `units` | anyOf(integer, null) |  | Predefined number of units (works with unit-based pricing only) |
| `min_units` | anyOf(integer, null) |  | Minimum number of units (works with unit-based pricing only) |
| `max_units` | anyOf(integer, null) |  | Maximum number of units (works with unit-based pricing only) |
| `allow_trial` | boolean |  | Whether to enable the trial period for the checkout session. If `false`, the trial period will be disabled, even if the selected product has a trial configured. |
| `customer_id` | anyOf(string (uuid4), null) |  | ID of an existing customer in the organization. The customer data will be pre-filled in the checkout form. The resulting order will be linked to this customer. |
| `is_business_customer` | boolean |  | Whether the customer is a business or an individual. If `true`, the customer will be required to fill their full billing address and billing name. |
| `external_customer_id` | anyOf(string, null) |  | ID of the customer in your system. If a matching customer exists on Polar, the resulting order will be linked to this customer. Otherwise, a new customer will be created with this external ID set. |
| `customer_name` | anyOf(string, null) |  |  |
| `customer_email` | anyOf(string (email), null) |  |  |
| `customer_ip_address` | anyOf(string (ipvanyaddress), null) |  |  |
| `customer_billing_name` | anyOf(string, null) |  |  |
| `customer_billing_address` | anyOf(`AddressInput`, null) |  |  |
| `customer_tax_id` | anyOf(string, null) |  |  |
| `customer_metadata` | object |  | Key-value object allowing you to store additional information that'll be copied to the created customer. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `subscription_id` | anyOf(string (uuid4), null) |  | ID of a subscription to upgrade. It must be on a free pricing. If checkout is successful, metadata set on this checkout will be copied to the subscription, and existing keys will be overwritten. |
| `success_url` | anyOf(string (uri), null) |  | URL where the customer will be redirected after a successful payment.You can add the `checkout_id={CHECKOUT_ID}` query parameter to retrieve the checkout session id. |
| `return_url` | anyOf(string (uri), null) |  | When set, a back button will be shown in the checkout to return to this URL. |
| `embed_origin` | anyOf(string, null) |  | If you plan to embed the checkout session, set this to the Origin of the embedding page. It'll allow the Polar iframe to communicate with the parent page. |
| `locale` | anyOf(string, null) |  |  |
| `product_price_id` | string (uuid4) | yes | ID of the product price to checkout. |

## CheckoutProduct

Product data for a checkout session.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `trial_interval` | anyOf(`TrialInterval`, null) | yes | The interval unit for the trial period. |
| `trial_interval_count` | anyOf(integer, null) | yes | The number of interval units for the trial period. |
| `name` | string | yes | The name of the product. |
| `description` | anyOf(string, null) | yes | The description of the product. |
| `visibility` | `ProductVisibility` | yes | The visibility of the product. |
| `recurring_interval` | anyOf(`RecurringInterval`, null) | yes | The recurring interval of the product. If `None`, the product is a one-time purchase. |
| `recurring_interval_count` | anyOf(integer, null) | yes | Number of interval units of the subscription. If this is set to 1 the charge will happen every interval (e.g. every month), if set to 2 it will be every other month, and so on. None for one-time products. |
| `meter_interval` | anyOf(`RecurringInterval`, null) | yes | The meter cycle of the product, independent of the billing interval. If `None`, metered concerns follow the billing interval. |
| `meter_interval_count` | anyOf(integer, null) | yes | Number of meter interval units. None when no meter cycle is set. |
| `is_recurring` | boolean | yes | Whether the product is a subscription. |
| `is_archived` | boolean | yes | Whether the product is archived and no longer available. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the product. |
| `prices` | array of oneOf(`LegacyRecurringProductPrice`, `ProductPrice`) | yes | List of prices for this product. |
| `benefits` | array of `BenefitPublic` | yes | List of benefits granted by the product. |
| `medias` | array of `ProductMediaFileRead` | yes | List of medias associated to the product. |

## CheckoutProductCreate

Create a new checkout session from a product.

**Deprecated**: Use `CheckoutProductsCreate` instead.

Metadata set on the checkout will be copied
to the resulting order and/or subscription.

| Field | Type | Required | Description |
|---|---|---|---|
| `trial_interval` | anyOf(`TrialInterval`, null) |  | The interval unit for the trial period. |
| `trial_interval_count` | anyOf(integer, null) |  | The number of interval units for the trial period. |
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `custom_field_data` | object |  | Key-value object storing custom field values. |
| `discount_id` | anyOf(string (uuid4), null) |  | ID of the discount to apply to the checkout. |
| `allow_discount_codes` | boolean |  | Whether to allow the customer to apply discount codes. If you apply a discount through `discount_id`, it'll still be applied, but the customer won't be able to change it. |
| `require_billing_address` | boolean |  | Whether to require the customer to fill their full billing address, instead of just the country. Customers in the US will always be required to fill their full address, regardless of this setting. If you preset the billing address, this setting will be automatically set to `true`. |
| `amount` | anyOf(integer, null) |  |  |
| `seats` | anyOf(integer, null) |  | Predefined number of seats (works with seat-based pricing only) |
| `min_seats` | anyOf(integer, null) |  | Minimum number of seats (works with seat-based pricing only) |
| `max_seats` | anyOf(integer, null) |  | Maximum number of seats (works with seat-based pricing only) |
| `units` | anyOf(integer, null) |  | Predefined number of units (works with unit-based pricing only) |
| `min_units` | anyOf(integer, null) |  | Minimum number of units (works with unit-based pricing only) |
| `max_units` | anyOf(integer, null) |  | Maximum number of units (works with unit-based pricing only) |
| `allow_trial` | boolean |  | Whether to enable the trial period for the checkout session. If `false`, the trial period will be disabled, even if the selected product has a trial configured. |
| `customer_id` | anyOf(string (uuid4), null) |  | ID of an existing customer in the organization. The customer data will be pre-filled in the checkout form. The resulting order will be linked to this customer. |
| `is_business_customer` | boolean |  | Whether the customer is a business or an individual. If `true`, the customer will be required to fill their full billing address and billing name. |
| `external_customer_id` | anyOf(string, null) |  | ID of the customer in your system. If a matching customer exists on Polar, the resulting order will be linked to this customer. Otherwise, a new customer will be created with this external ID set. |
| `customer_name` | anyOf(string, null) |  |  |
| `customer_email` | anyOf(string (email), null) |  |  |
| `customer_ip_address` | anyOf(string (ipvanyaddress), null) |  |  |
| `customer_billing_name` | anyOf(string, null) |  |  |
| `customer_billing_address` | anyOf(`AddressInput`, null) |  |  |
| `customer_tax_id` | anyOf(string, null) |  |  |
| `customer_metadata` | object |  | Key-value object allowing you to store additional information that'll be copied to the created customer. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `subscription_id` | anyOf(string (uuid4), null) |  | ID of a subscription to upgrade. It must be on a free pricing. If checkout is successful, metadata set on this checkout will be copied to the subscription, and existing keys will be overwritten. |
| `success_url` | anyOf(string (uri), null) |  | URL where the customer will be redirected after a successful payment.You can add the `checkout_id={CHECKOUT_ID}` query parameter to retrieve the checkout session id. |
| `return_url` | anyOf(string (uri), null) |  | When set, a back button will be shown in the checkout to return to this URL. |
| `embed_origin` | anyOf(string, null) |  | If you plan to embed the checkout session, set this to the Origin of the embedding page. It'll allow the Polar iframe to communicate with the parent page. |
| `locale` | anyOf(string, null) |  |  |
| `currency` | anyOf(`PresentmentCurrency`, null) |  |  |
| `product_id` | string (uuid4) | yes | ID of the product to checkout. First available price will be selected. |

## CheckoutProductsCreate

Create a new checkout session from a list of products.
Customers will be able to switch between those products.

Metadata set on the checkout will be copied
to the resulting order and/or subscription.

| Field | Type | Required | Description |
|---|---|---|---|
| `trial_interval` | anyOf(`TrialInterval`, null) |  | The interval unit for the trial period. |
| `trial_interval_count` | anyOf(integer, null) |  | The number of interval units for the trial period. |
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `custom_field_data` | object |  | Key-value object storing custom field values. |
| `discount_id` | anyOf(string (uuid4), null) |  | ID of the discount to apply to the checkout. |
| `allow_discount_codes` | boolean |  | Whether to allow the customer to apply discount codes. If you apply a discount through `discount_id`, it'll still be applied, but the customer won't be able to change it. |
| `require_billing_address` | boolean |  | Whether to require the customer to fill their full billing address, instead of just the country. Customers in the US will always be required to fill their full address, regardless of this setting. If you preset the billing address, this setting will be automatically set to `true`. |
| `amount` | anyOf(integer, null) |  |  |
| `seats` | anyOf(integer, null) |  | Predefined number of seats (works with seat-based pricing only) |
| `min_seats` | anyOf(integer, null) |  | Minimum number of seats (works with seat-based pricing only) |
| `max_seats` | anyOf(integer, null) |  | Maximum number of seats (works with seat-based pricing only) |
| `units` | anyOf(integer, null) |  | Predefined number of units (works with unit-based pricing only) |
| `min_units` | anyOf(integer, null) |  | Minimum number of units (works with unit-based pricing only) |
| `max_units` | anyOf(integer, null) |  | Maximum number of units (works with unit-based pricing only) |
| `allow_trial` | boolean |  | Whether to enable the trial period for the checkout session. If `false`, the trial period will be disabled, even if the selected product has a trial configured. |
| `customer_id` | anyOf(string (uuid4), null) |  | ID of an existing customer in the organization. The customer data will be pre-filled in the checkout form. The resulting order will be linked to this customer. |
| `is_business_customer` | boolean |  | Whether the customer is a business or an individual. If `true`, the customer will be required to fill their full billing address and billing name. |
| `external_customer_id` | anyOf(string, null) |  | ID of the customer in your system. If a matching customer exists on Polar, the resulting order will be linked to this customer. Otherwise, a new customer will be created with this external ID set. |
| `customer_name` | anyOf(string, null) |  |  |
| `customer_email` | anyOf(string (email), null) |  |  |
| `customer_ip_address` | anyOf(string (ipvanyaddress), null) |  |  |
| `customer_billing_name` | anyOf(string, null) |  |  |
| `customer_billing_address` | anyOf(`AddressInput`, null) |  |  |
| `customer_tax_id` | anyOf(string, null) |  |  |
| `customer_metadata` | object |  | Key-value object allowing you to store additional information that'll be copied to the created customer. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `subscription_id` | anyOf(string (uuid4), null) |  | ID of a subscription to upgrade. It must be on a free pricing. If checkout is successful, metadata set on this checkout will be copied to the subscription, and existing keys will be overwritten. |
| `success_url` | anyOf(string (uri), null) |  | URL where the customer will be redirected after a successful payment.You can add the `checkout_id={CHECKOUT_ID}` query parameter to retrieve the checkout session id. |
| `return_url` | anyOf(string (uri), null) |  | When set, a back button will be shown in the checkout to return to this URL. |
| `embed_origin` | anyOf(string, null) |  | If you plan to embed the checkout session, set this to the Origin of the embedding page. It'll allow the Polar iframe to communicate with the parent page. |
| `locale` | anyOf(string, null) |  |  |
| `currency` | anyOf(`PresentmentCurrency`, null) |  |  |
| `products` | array of string (uuid4) | yes | List of product IDs available to select at that checkout. The first one will be selected by default. |
| `prices` | anyOf(object, null) |  | Optional mapping of product IDs to a list of ad-hoc prices to create for that product. If not set, catalog prices of the product will be used. |

## CheckoutPublic

Checkout session data retrieved using the client secret.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `custom_field_data` | object |  | Key-value object storing custom field values. |
| `payment_processor` | `PaymentProcessor` | yes | Payment processor used. |
| `status` | `CheckoutStatus` | yes | Status of the checkout session. - Open: the checkout session was opened. - Expired: the checkout session was expired and is no more accessible. - Confirmed: the user on the checkout session clicked Pay. This is not indicative of the payment's success status. - Failed: the checkout definitely failed for technical reasons and cannot be retried. In most cases, this state is never reached. - Succeeded: the payment on the checkout was performed successfully. |
| `client_secret` | string | yes | Client secret used to update and complete the checkout session from the client. |
| `url` | string | yes | URL where the customer can access the checkout session. |
| `expires_at` | string (date-time) | yes | Expiration date and time of the checkout session. |
| `success_url` | string | yes | URL where the customer will be redirected after a successful payment. |
| `return_url` | anyOf(string, null) | yes | When set, a back button will be shown in the checkout to return to this URL. |
| `embed_origin` | anyOf(string, null) | yes | When checkout is embedded, represents the Origin of the page embedding the checkout. Used as a security measure to send messages only to the embedding page. |
| `amount` | integer | yes | Amount in cents, before discounts and taxes. |
| `seats` | anyOf(integer, null) |  | Predefined number of seats (works with seat-based pricing only) |
| `min_seats` | anyOf(integer, null) |  | Minimum number of seats (works with seat-based pricing only) |
| `max_seats` | anyOf(integer, null) |  | Maximum number of seats (works with seat-based pricing only) |
| `units` | anyOf(integer, null) | yes | Predefined number of units (works with unit-based pricing only) |
| `min_units` | anyOf(integer, null) | yes | Minimum number of units (works with unit-based pricing only) |
| `max_units` | anyOf(integer, null) | yes | Maximum number of units (works with unit-based pricing only) |
| `discount_amount` | integer | yes | Discount amount in cents. |
| `net_amount` | integer | yes | Amount in cents, after discounts but before taxes. |
| `tax_amount` | anyOf(integer, null) | yes | Sales tax amount in cents. If `null`, it means there is no enough information yet to calculate it. |
| `tax_behavior` | anyOf(`TaxBehavior`, null) | yes | Tax behavior of the checkout. `inclusive` means the price includes tax, `exclusive` means tax is added on top. If `null`, tax is not yet calculated. |
| `total_amount` | integer | yes | Amount in cents, after discounts and taxes. |
| `currency` | string | yes | Currency code of the checkout session. |
| `allow_trial` | anyOf(boolean, null) | yes | Whether to enable the trial period for the checkout session. If `false`, the trial period will be disabled, even if the selected product has a trial configured. |
| `active_trial_interval` | anyOf(`TrialInterval`, null) | yes | Interval unit of the trial period, if any. This value is either set from the checkout, if `trial_interval` is set, or from the selected product. |
| `active_trial_interval_count` | anyOf(integer, null) | yes | Number of interval units of the trial period, if any. This value is either set from the checkout, if `trial_interval_count` is set, or from the selected product. |
| `trial_end` | anyOf(string (date-time), null) | yes | End date and time of the trial period, if any. |
| `organization_id` | string (uuid4) | yes | ID of the organization owning the checkout session. |
| `product_id` | anyOf(string (uuid4), null) | yes | ID of the product to checkout. |
| `product_price_id` | anyOf(string (uuid4), null) | yes | ID of the product price to checkout. |
| `discount_id` | anyOf(string (uuid4), null) | yes | ID of the discount applied to the checkout. |
| `allow_discount_codes` | boolean | yes | Whether to allow the customer to apply discount codes. If you apply a discount through `discount_id`, it'll still be applied, but the customer won't be able to change it. |
| `require_billing_address` | boolean | yes | Whether to require the customer to fill their full billing address, instead of just the country. Customers in the US will always be required to fill their full address, regardless of this setting. If you preset the billing address, this setting will be automatically set to `true`. |
| `is_discount_applicable` | boolean | yes | Whether the discount is applicable to the checkout. Typically, free and custom prices are not discountable. |
| `is_free_product_price` | boolean | yes | Whether the product price is free, regardless of discounts. |
| `is_payment_required` | boolean | yes | Whether the checkout requires payment, e.g. in case of free products or discounts that cover the total amount. |
| `is_payment_setup_required` | boolean | yes | Whether the checkout requires setting up a payment method, regardless of the amount, e.g. subscriptions that have first free cycles. |
| `is_payment_form_required` | boolean | yes | Whether the checkout requires a payment form, whether because of a payment or payment method setup. |
| `customer_id` | anyOf(string (uuid4), null) | yes |  |
| `is_business_customer` | boolean | yes | Whether the customer is a business or an individual. If `true`, the customer will be required to fill their full billing address and billing name. |
| `customer_name` | anyOf(string, null) | yes | Name of the customer. |
| `customer_email` | anyOf(string, null) | yes | Email address of the customer. |
| `customer_ip_address` | anyOf(string (ipvanyaddress), null) | yes |  |
| `customer_billing_name` | anyOf(string, null) | yes |  |
| `customer_billing_address` | anyOf(`Address`, null) | yes |  |
| `customer_tax_id` | anyOf(string, null) | yes |  |
| `locale` | anyOf(string, null) |  |  |
| `payment_method_type` | anyOf(string, null) | yes | Payment method type selected by the customer in the checkout form, e.g. `card`, `apple_pay` or `upi`. |
| `payment_processor_metadata` | object | yes |  |
| `billing_address_fields` | `CheckoutBillingAddressFields` | yes | Determine which billing address fields should be disabled, optional or required in the checkout form. |
| `products` | array of `CheckoutProduct` | yes | List of products available to select. |
| `product` | anyOf(`CheckoutProduct`, null) | yes | Product selected to checkout. |
| `product_price` | anyOf(oneOf(`LegacyRecurringProductPrice`, `ProductPrice`), null) | yes | Price of the selected product. |
| `prices` | anyOf(object, null) | yes | Mapping of product IDs to their list of prices. |
| `discount` | anyOf(oneOf(`CheckoutDiscountFixedOnceForeverDuration`, `CheckoutDiscountFixedRepeatDuration`, `CheckoutDiscountPercentageOnceForeverDuration`, `CheckoutDiscountPercentageRepeatDuration`), null) | yes |  |
| `organization` | `CheckoutOrganization` | yes |  |
| `attached_custom_fields` | anyOf(array of `AttachedCustomField`, null) | yes |  |

## CheckoutPublicConfirmed

Checkout session data retrieved using the client secret after confirmation.

It contains a customer session token to retrieve order information
right after the checkout.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `custom_field_data` | object |  | Key-value object storing custom field values. |
| `payment_processor` | `PaymentProcessor` | yes | Payment processor used. |
| `status` | string | yes |  |
| `client_secret` | string | yes | Client secret used to update and complete the checkout session from the client. |
| `url` | string | yes | URL where the customer can access the checkout session. |
| `expires_at` | string (date-time) | yes | Expiration date and time of the checkout session. |
| `success_url` | string | yes | URL where the customer will be redirected after a successful payment. |
| `return_url` | anyOf(string, null) | yes | When set, a back button will be shown in the checkout to return to this URL. |
| `embed_origin` | anyOf(string, null) | yes | When checkout is embedded, represents the Origin of the page embedding the checkout. Used as a security measure to send messages only to the embedding page. |
| `amount` | integer | yes | Amount in cents, before discounts and taxes. |
| `seats` | anyOf(integer, null) |  | Predefined number of seats (works with seat-based pricing only) |
| `min_seats` | anyOf(integer, null) |  | Minimum number of seats (works with seat-based pricing only) |
| `max_seats` | anyOf(integer, null) |  | Maximum number of seats (works with seat-based pricing only) |
| `units` | anyOf(integer, null) | yes | Predefined number of units (works with unit-based pricing only) |
| `min_units` | anyOf(integer, null) | yes | Minimum number of units (works with unit-based pricing only) |
| `max_units` | anyOf(integer, null) | yes | Maximum number of units (works with unit-based pricing only) |
| `discount_amount` | integer | yes | Discount amount in cents. |
| `net_amount` | integer | yes | Amount in cents, after discounts but before taxes. |
| `tax_amount` | anyOf(integer, null) | yes | Sales tax amount in cents. If `null`, it means there is no enough information yet to calculate it. |
| `tax_behavior` | anyOf(`TaxBehavior`, null) | yes | Tax behavior of the checkout. `inclusive` means the price includes tax, `exclusive` means tax is added on top. If `null`, tax is not yet calculated. |
| `total_amount` | integer | yes | Amount in cents, after discounts and taxes. |
| `currency` | string | yes | Currency code of the checkout session. |
| `allow_trial` | anyOf(boolean, null) | yes | Whether to enable the trial period for the checkout session. If `false`, the trial period will be disabled, even if the selected product has a trial configured. |
| `active_trial_interval` | anyOf(`TrialInterval`, null) | yes | Interval unit of the trial period, if any. This value is either set from the checkout, if `trial_interval` is set, or from the selected product. |
| `active_trial_interval_count` | anyOf(integer, null) | yes | Number of interval units of the trial period, if any. This value is either set from the checkout, if `trial_interval_count` is set, or from the selected product. |
| `trial_end` | anyOf(string (date-time), null) | yes | End date and time of the trial period, if any. |
| `organization_id` | string (uuid4) | yes | ID of the organization owning the checkout session. |
| `product_id` | anyOf(string (uuid4), null) | yes | ID of the product to checkout. |
| `product_price_id` | anyOf(string (uuid4), null) | yes | ID of the product price to checkout. |
| `discount_id` | anyOf(string (uuid4), null) | yes | ID of the discount applied to the checkout. |
| `allow_discount_codes` | boolean | yes | Whether to allow the customer to apply discount codes. If you apply a discount through `discount_id`, it'll still be applied, but the customer won't be able to change it. |
| `require_billing_address` | boolean | yes | Whether to require the customer to fill their full billing address, instead of just the country. Customers in the US will always be required to fill their full address, regardless of this setting. If you preset the billing address, this setting will be automatically set to `true`. |
| `is_discount_applicable` | boolean | yes | Whether the discount is applicable to the checkout. Typically, free and custom prices are not discountable. |
| `is_free_product_price` | boolean | yes | Whether the product price is free, regardless of discounts. |
| `is_payment_required` | boolean | yes | Whether the checkout requires payment, e.g. in case of free products or discounts that cover the total amount. |
| `is_payment_setup_required` | boolean | yes | Whether the checkout requires setting up a payment method, regardless of the amount, e.g. subscriptions that have first free cycles. |
| `is_payment_form_required` | boolean | yes | Whether the checkout requires a payment form, whether because of a payment or payment method setup. |
| `customer_id` | anyOf(string (uuid4), null) | yes |  |
| `is_business_customer` | boolean | yes | Whether the customer is a business or an individual. If `true`, the customer will be required to fill their full billing address and billing name. |
| `customer_name` | anyOf(string, null) | yes | Name of the customer. |
| `customer_email` | anyOf(string, null) | yes | Email address of the customer. |
| `customer_ip_address` | anyOf(string (ipvanyaddress), null) | yes |  |
| `customer_billing_name` | anyOf(string, null) | yes |  |
| `customer_billing_address` | anyOf(`Address`, null) | yes |  |
| `customer_tax_id` | anyOf(string, null) | yes |  |
| `locale` | anyOf(string, null) |  |  |
| `payment_method_type` | anyOf(string, null) | yes | Payment method type selected by the customer in the checkout form, e.g. `card`, `apple_pay` or `upi`. |
| `payment_processor_metadata` | object | yes |  |
| `billing_address_fields` | `CheckoutBillingAddressFields` | yes | Determine which billing address fields should be disabled, optional or required in the checkout form. |
| `products` | array of `CheckoutProduct` | yes | List of products available to select. |
| `product` | anyOf(`CheckoutProduct`, null) | yes | Product selected to checkout. |
| `product_price` | anyOf(oneOf(`LegacyRecurringProductPrice`, `ProductPrice`), null) | yes | Price of the selected product. |
| `prices` | anyOf(object, null) | yes | Mapping of product IDs to their list of prices. |
| `discount` | anyOf(oneOf(`CheckoutDiscountFixedOnceForeverDuration`, `CheckoutDiscountFixedRepeatDuration`, `CheckoutDiscountPercentageOnceForeverDuration`, `CheckoutDiscountPercentageRepeatDuration`), null) | yes |  |
| `organization` | `CheckoutOrganization` | yes |  |
| `attached_custom_fields` | anyOf(array of `AttachedCustomField`, null) | yes |  |
| `customer_session_token` | anyOf(string, null) | yes |  |

## CheckoutSortProperty

Type: string enum: created_at, -created_at, expires_at, -expires_at, status, -status

## CheckoutStatus

Type: string enum: open, expired, confirmed, succeeded, failed

## CheckoutUpdate

Update an existing checkout session using an access token.

| Field | Type | Required | Description |
|---|---|---|---|
| `custom_field_data` | object |  | Key-value object storing custom field values. |
| `product_id` | anyOf(string (uuid4), null) |  | ID of the product to checkout. Must be present in the checkout's product list. |
| `amount` | anyOf(integer, null) |  |  |
| `seats` | anyOf(integer, null) |  | Number of seats for seat-based pricing. |
| `units` | anyOf(integer, null) |  | Number of units for unit-based pricing. |
| `is_business_customer` | anyOf(boolean, null) |  |  |
| `customer_name` | anyOf(string, null) |  |  |
| `customer_email` | anyOf(string (email), null) |  |  |
| `customer_billing_name` | anyOf(string, null) |  |  |
| `customer_billing_address` | anyOf(`AddressInput`, null) |  |  |
| `customer_tax_id` | anyOf(string, null) |  |  |
| `locale` | anyOf(string, null) |  |  |
| `trial_interval` | anyOf(`TrialInterval`, null) |  | The interval unit for the trial period. |
| `trial_interval_count` | anyOf(integer, null) |  | The number of interval units for the trial period. |
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `currency` | anyOf(`PresentmentCurrency`, null) |  |  |
| `discount_id` | anyOf(string (uuid4), null) |  | ID of the discount to apply to the checkout. |
| `allow_discount_codes` | anyOf(boolean, null) |  | Whether to allow the customer to apply discount codes. If you apply a discount through `discount_id`, it'll still be applied, but the customer won't be able to change it. |
| `require_billing_address` | anyOf(boolean, null) |  | Whether to require the customer to fill their full billing address, instead of just the country. Customers in the US will always be required to fill their full address, regardless of this setting. If you preset the billing address, this setting will be automatically set to `true`. |
| `allow_trial` | anyOf(boolean, null) |  | Whether to enable the trial period for the checkout session. If `false`, the trial period will be disabled, even if the selected product has a trial configured. |
| `customer_ip_address` | anyOf(string (ipvanyaddress), null) |  |  |
| `customer_metadata` | anyOf(object, null) |  | Key-value object allowing you to store additional information that'll be copied to the created customer. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `success_url` | anyOf(string (uri), null) |  | URL where the customer will be redirected after a successful payment.You can add the `checkout_id={CHECKOUT_ID}` query parameter to retrieve the checkout session id. |
| `return_url` | anyOf(string (uri), null) |  | When set, a back button will be shown in the checkout to return to this URL. |
| `embed_origin` | anyOf(string, null) |  | If you plan to embed the checkout session, set this to the Origin of the embedding page. It'll allow the Polar iframe to communicate with the parent page. |
| `product_price_id` | anyOf(string (uuid4), null) |  | ID of the product price to checkout. Must correspond to a price present in the checkout's product list. |

## CheckoutUpdatePublic

Update an existing checkout session using the client secret.

| Field | Type | Required | Description |
|---|---|---|---|
| `custom_field_data` | object |  | Key-value object storing custom field values. |
| `product_id` | anyOf(string (uuid4), null) |  | ID of the product to checkout. Must be present in the checkout's product list. |
| `amount` | anyOf(integer, null) |  |  |
| `seats` | anyOf(integer, null) |  | Number of seats for seat-based pricing. |
| `units` | anyOf(integer, null) |  | Number of units for unit-based pricing. |
| `is_business_customer` | anyOf(boolean, null) |  |  |
| `customer_name` | anyOf(string, null) |  |  |
| `customer_email` | anyOf(string (email), null) |  |  |
| `customer_billing_name` | anyOf(string, null) |  |  |
| `customer_billing_address` | anyOf(`AddressInput`, null) |  |  |
| `customer_tax_id` | anyOf(string, null) |  |  |
| `locale` | anyOf(string, null) |  |  |
| `payment_method_type` | anyOf(string, null) |  | Payment method type selected by the customer in the checkout form, e.g. `card`, `apple_pay` or `upi`. |
| `discount_code` | anyOf(string, null) |  | Discount code to apply to the checkout. |
| `allow_trial` | anyOf(boolean, null) |  | Disable the trial period for the checkout session. It's mainly useful when the trial is blocked because the customer already redeemed one. |
| `product_price_id` | anyOf(string (uuid4), null) |  | ID of the product price to checkout. Must correspond to a price present in the checkout's product list. |

## CostMetadata-Input

| Field | Type | Required | Description |
|---|---|---|---|
| `amount` | anyOf(number, string) | yes | The amount in cents. |
| `currency` | string | yes | The currency. Currently, only `usd` is supported. |

## CostMetadata-Output

| Field | Type | Required | Description |
|---|---|---|---|
| `amount` | string | yes | The amount in cents. |
| `currency` | string | yes | The currency. Currently, only `usd` is supported. |

## CountAggregation

| Field | Type | Required | Description |
|---|---|---|---|
| `func` | string |  |  |

## CountryAlpha2

Type: string enum: AD, AE, AF, AG, AI, AL, AM, AO, AQ, AR, AS, AT

## CountryAlpha2Input

Type: string enum: AD, AE, AF, AG, AI, AL, AM, AO, AQ, AR, AS, AT

## CursorPagination

| Field | Type | Required | Description |
|---|---|---|---|
| `has_next_page` | boolean | yes |  |

## CustomField

Type: oneOf(`CustomFieldText`, `CustomFieldNumber`, `CustomFieldDate`, `CustomFieldCheckbox`, `CustomFieldSelect`)

## CustomFieldCheckbox

Schema for a custom field of type checkbox.

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `metadata` | `MetadataOutputType` | yes |  |
| `type` | string | yes |  |
| `slug` | string | yes | Identifier of the custom field. It'll be used as key when storing the value. |
| `name` | string | yes | Name of the custom field. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the custom field. |
| `properties` | `CustomFieldCheckboxProperties` | yes |  |

## CustomFieldCheckboxProperties

| Field | Type | Required | Description |
|---|---|---|---|
| `form_label` | string |  |  |
| `form_help_text` | string |  |  |
| `form_placeholder` | string |  |  |

## CustomFieldCreate

Type: oneOf(`CustomFieldCreateText`, `CustomFieldCreateNumber`, `CustomFieldCreateDate`, `CustomFieldCreateCheckbox`, `CustomFieldCreateSelect`)

## CustomFieldCreateCheckbox

Schema to create a custom field of type checkbox.

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `type` | string | yes |  |
| `slug` | string | yes | Identifier of the custom field. It'll be used as key when storing the value. Must be unique across the organization.It can only contain ASCII letters, numbers and hyphens. |
| `name` | string | yes | Name of the custom field. |
| `organization_id` | anyOf(string (uuid4), null) |  | The ID of the organization owning the custom field. **Required unless you use an organization token.** |
| `properties` | `CustomFieldCheckboxProperties` | yes |  |

## CustomFieldCreateDate

Schema to create a custom field of type date.

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `type` | string | yes |  |
| `slug` | string | yes | Identifier of the custom field. It'll be used as key when storing the value. Must be unique across the organization.It can only contain ASCII letters, numbers and hyphens. |
| `name` | string | yes | Name of the custom field. |
| `organization_id` | anyOf(string (uuid4), null) |  | The ID of the organization owning the custom field. **Required unless you use an organization token.** |
| `properties` | `CustomFieldDateProperties` | yes |  |

## CustomFieldCreateNumber

Schema to create a custom field of type number.

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `type` | string | yes |  |
| `slug` | string | yes | Identifier of the custom field. It'll be used as key when storing the value. Must be unique across the organization.It can only contain ASCII letters, numbers and hyphens. |
| `name` | string | yes | Name of the custom field. |
| `organization_id` | anyOf(string (uuid4), null) |  | The ID of the organization owning the custom field. **Required unless you use an organization token.** |
| `properties` | `CustomFieldNumberProperties` | yes |  |

## CustomFieldCreateSelect

Schema to create a custom field of type select.

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `type` | string | yes |  |
| `slug` | string | yes | Identifier of the custom field. It'll be used as key when storing the value. Must be unique across the organization.It can only contain ASCII letters, numbers and hyphens. |
| `name` | string | yes | Name of the custom field. |
| `organization_id` | anyOf(string (uuid4), null) |  | The ID of the organization owning the custom field. **Required unless you use an organization token.** |
| `properties` | `CustomFieldSelectProperties` | yes |  |

## CustomFieldCreateText

Schema to create a custom field of type text.

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `type` | string | yes |  |
| `slug` | string | yes | Identifier of the custom field. It'll be used as key when storing the value. Must be unique across the organization.It can only contain ASCII letters, numbers and hyphens. |
| `name` | string | yes | Name of the custom field. |
| `organization_id` | anyOf(string (uuid4), null) |  | The ID of the organization owning the custom field. **Required unless you use an organization token.** |
| `properties` | `CustomFieldTextProperties` | yes |  |

## CustomFieldDate

Schema for a custom field of type date.

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `metadata` | `MetadataOutputType` | yes |  |
| `type` | string | yes |  |
| `slug` | string | yes | Identifier of the custom field. It'll be used as key when storing the value. |
| `name` | string | yes | Name of the custom field. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the custom field. |
| `properties` | `CustomFieldDateProperties` | yes |  |

## CustomFieldDateProperties

| Field | Type | Required | Description |
|---|---|---|---|
| `form_label` | string |  |  |
| `form_help_text` | string |  |  |
| `form_placeholder` | string |  |  |
| `ge` | integer |  |  |
| `le` | integer |  |  |

## CustomFieldNumber

Schema for a custom field of type number.

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `metadata` | `MetadataOutputType` | yes |  |
| `type` | string | yes |  |
| `slug` | string | yes | Identifier of the custom field. It'll be used as key when storing the value. |
| `name` | string | yes | Name of the custom field. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the custom field. |
| `properties` | `CustomFieldNumberProperties` | yes |  |

## CustomFieldNumberProperties

| Field | Type | Required | Description |
|---|---|---|---|
| `form_label` | string |  |  |
| `form_help_text` | string |  |  |
| `form_placeholder` | string |  |  |
| `ge` | integer |  |  |
| `le` | integer |  |  |

## CustomFieldSelect

Schema for a custom field of type select.

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `metadata` | `MetadataOutputType` | yes |  |
| `type` | string | yes |  |
| `slug` | string | yes | Identifier of the custom field. It'll be used as key when storing the value. |
| `name` | string | yes | Name of the custom field. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the custom field. |
| `properties` | `CustomFieldSelectProperties` | yes |  |

## CustomFieldSelectOption

| Field | Type | Required | Description |
|---|---|---|---|
| `value` | string | yes |  |
| `label` | string | yes |  |

## CustomFieldSelectProperties

| Field | Type | Required | Description |
|---|---|---|---|
| `form_label` | string |  |  |
| `form_help_text` | string |  |  |
| `form_placeholder` | string |  |  |
| `options` | array of `CustomFieldSelectOption` | yes |  |

## CustomFieldSortProperty

Type: string enum: created_at, -created_at, slug, -slug, name, -name, type, -type

## CustomFieldText

Schema for a custom field of type text.

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `metadata` | `MetadataOutputType` | yes |  |
| `type` | string | yes |  |
| `slug` | string | yes | Identifier of the custom field. It'll be used as key when storing the value. |
| `name` | string | yes | Name of the custom field. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the custom field. |
| `properties` | `CustomFieldTextProperties` | yes |  |

## CustomFieldTextProperties

| Field | Type | Required | Description |
|---|---|---|---|
| `form_label` | string |  |  |
| `form_help_text` | string |  |  |
| `form_placeholder` | string |  |  |
| `textarea` | boolean |  |  |
| `min_length` | integer |  |  |
| `max_length` | integer |  |  |

## CustomFieldType

Type: string enum: text, number, date, checkbox, select

## CustomFieldUpdate

Type: oneOf(`CustomFieldUpdateText`, `CustomFieldUpdateNumber`, `CustomFieldUpdateDate`, `CustomFieldUpdateCheckbox`, `CustomFieldUpdateSelect`)

## CustomFieldUpdateCheckbox

Schema to update a custom field of type checkbox.

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `name` | anyOf(string, null) |  |  |
| `slug` | anyOf(string, null) |  |  |
| `type` | string | yes |  |
| `properties` | anyOf(`CustomFieldCheckboxProperties`, null) |  |  |

## CustomFieldUpdateDate

Schema to update a custom field of type date.

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `name` | anyOf(string, null) |  |  |
| `slug` | anyOf(string, null) |  |  |
| `type` | string | yes |  |
| `properties` | anyOf(`CustomFieldDateProperties`, null) |  |  |

## CustomFieldUpdateNumber

Schema to update a custom field of type number.

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `name` | anyOf(string, null) |  |  |
| `slug` | anyOf(string, null) |  |  |
| `type` | string | yes |  |
| `properties` | anyOf(`CustomFieldNumberProperties`, null) |  |  |

## CustomFieldUpdateSelect

Schema to update a custom field of type select.

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `name` | anyOf(string, null) |  |  |
| `slug` | anyOf(string, null) |  |  |
| `type` | string | yes |  |
| `properties` | anyOf(`CustomFieldSelectProperties`, null) |  |  |

## CustomFieldUpdateText

Schema to update a custom field of type text.

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `name` | anyOf(string, null) |  |  |
| `slug` | anyOf(string, null) |  |  |
| `type` | string | yes |  |
| `properties` | anyOf(`CustomFieldTextProperties`, null) |  |  |

## Customer

Type: oneOf(`CustomerIndividual`, `CustomerTeam`)

## CustomerBenefitGrant

Type: anyOf(`CustomerBenefitGrantDiscord`, `CustomerBenefitGrantGitHubRepository`, `CustomerBenefitGrantDownloadables`, `CustomerBenefitGrantLicenseKeys`, `CustomerBenefitGrantCustom`, `CustomerBenefitGrantMeterCredit`, `CustomerBenefitGrantFeatureFlag`, `CustomerBenefitGrantSlackSharedChannel`)

## CustomerBenefitGrantCustom

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `granted_at` | anyOf(string (date-time), null) | yes |  |
| `revoked_at` | anyOf(string (date-time), null) | yes |  |
| `customer_id` | string (uuid4) | yes |  |
| `member_id` | anyOf(string (uuid4), null) |  |  |
| `benefit_id` | string (uuid4) | yes |  |
| `subscription_id` | anyOf(string (uuid4), null) | yes |  |
| `order_id` | anyOf(string (uuid4), null) | yes |  |
| `is_granted` | boolean | yes |  |
| `is_revoked` | boolean | yes |  |
| `error` | anyOf(`BenefitGrantError`, null) |  |  |
| `customer` | `CustomerPortalCustomer` | yes |  |
| `benefit` | `BenefitCustomSubscriber` | yes |  |
| `properties` | `BenefitGrantCustomProperties` | yes |  |

## CustomerBenefitGrantCustomUpdate

| Field | Type | Required | Description |
|---|---|---|---|
| `benefit_type` | string | yes |  |

## CustomerBenefitGrantDiscord

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `granted_at` | anyOf(string (date-time), null) | yes |  |
| `revoked_at` | anyOf(string (date-time), null) | yes |  |
| `customer_id` | string (uuid4) | yes |  |
| `member_id` | anyOf(string (uuid4), null) |  |  |
| `benefit_id` | string (uuid4) | yes |  |
| `subscription_id` | anyOf(string (uuid4), null) | yes |  |
| `order_id` | anyOf(string (uuid4), null) | yes |  |
| `is_granted` | boolean | yes |  |
| `is_revoked` | boolean | yes |  |
| `error` | anyOf(`BenefitGrantError`, null) |  |  |
| `customer` | `CustomerPortalCustomer` | yes |  |
| `member` | anyOf(`CustomerBenefitGrantMember`, null) |  |  |
| `benefit` | `BenefitDiscordSubscriber` | yes |  |
| `properties` | `BenefitGrantDiscordProperties` | yes |  |

## CustomerBenefitGrantDiscordPropertiesUpdate

| Field | Type | Required | Description |
|---|---|---|---|
| `account_id` | anyOf(string, null) | yes |  |

## CustomerBenefitGrantDiscordUpdate

| Field | Type | Required | Description |
|---|---|---|---|
| `benefit_type` | string | yes |  |
| `properties` | `CustomerBenefitGrantDiscordPropertiesUpdate` | yes |  |

## CustomerBenefitGrantDownloadables

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `granted_at` | anyOf(string (date-time), null) | yes |  |
| `revoked_at` | anyOf(string (date-time), null) | yes |  |
| `customer_id` | string (uuid4) | yes |  |
| `member_id` | anyOf(string (uuid4), null) |  |  |
| `benefit_id` | string (uuid4) | yes |  |
| `subscription_id` | anyOf(string (uuid4), null) | yes |  |
| `order_id` | anyOf(string (uuid4), null) | yes |  |
| `is_granted` | boolean | yes |  |
| `is_revoked` | boolean | yes |  |
| `error` | anyOf(`BenefitGrantError`, null) |  |  |
| `customer` | `CustomerPortalCustomer` | yes |  |
| `benefit` | `BenefitDownloadablesSubscriber` | yes |  |
| `properties` | `BenefitGrantDownloadablesProperties` | yes |  |

## CustomerBenefitGrantDownloadablesUpdate

| Field | Type | Required | Description |
|---|---|---|---|
| `benefit_type` | string | yes |  |

## CustomerBenefitGrantFeatureFlag

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `granted_at` | anyOf(string (date-time), null) | yes |  |
| `revoked_at` | anyOf(string (date-time), null) | yes |  |
| `customer_id` | string (uuid4) | yes |  |
| `member_id` | anyOf(string (uuid4), null) |  |  |
| `benefit_id` | string (uuid4) | yes |  |
| `subscription_id` | anyOf(string (uuid4), null) | yes |  |
| `order_id` | anyOf(string (uuid4), null) | yes |  |
| `is_granted` | boolean | yes |  |
| `is_revoked` | boolean | yes |  |
| `error` | anyOf(`BenefitGrantError`, null) |  |  |
| `customer` | `CustomerPortalCustomer` | yes |  |
| `benefit` | `BenefitFeatureFlagSubscriber` | yes |  |
| `properties` | `BenefitGrantFeatureFlagProperties` | yes |  |

## CustomerBenefitGrantFeatureFlagUpdate

| Field | Type | Required | Description |
|---|---|---|---|
| `benefit_type` | string | yes |  |

## CustomerBenefitGrantGitHubRepository

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `granted_at` | anyOf(string (date-time), null) | yes |  |
| `revoked_at` | anyOf(string (date-time), null) | yes |  |
| `customer_id` | string (uuid4) | yes |  |
| `member_id` | anyOf(string (uuid4), null) |  |  |
| `benefit_id` | string (uuid4) | yes |  |
| `subscription_id` | anyOf(string (uuid4), null) | yes |  |
| `order_id` | anyOf(string (uuid4), null) | yes |  |
| `is_granted` | boolean | yes |  |
| `is_revoked` | boolean | yes |  |
| `error` | anyOf(`BenefitGrantError`, null) |  |  |
| `customer` | `CustomerPortalCustomer` | yes |  |
| `member` | anyOf(`CustomerBenefitGrantMember`, null) |  |  |
| `benefit` | `BenefitGitHubRepositorySubscriber` | yes |  |
| `properties` | `BenefitGrantGitHubRepositoryProperties` | yes |  |

## CustomerBenefitGrantGitHubRepositoryPropertiesUpdate

| Field | Type | Required | Description |
|---|---|---|---|
| `account_id` | anyOf(string, null) | yes |  |

## CustomerBenefitGrantGitHubRepositoryUpdate

| Field | Type | Required | Description |
|---|---|---|---|
| `benefit_type` | string | yes |  |
| `properties` | `CustomerBenefitGrantGitHubRepositoryPropertiesUpdate` | yes |  |

## CustomerBenefitGrantLicenseKeys

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `granted_at` | anyOf(string (date-time), null) | yes |  |
| `revoked_at` | anyOf(string (date-time), null) | yes |  |
| `customer_id` | string (uuid4) | yes |  |
| `member_id` | anyOf(string (uuid4), null) |  |  |
| `benefit_id` | string (uuid4) | yes |  |
| `subscription_id` | anyOf(string (uuid4), null) | yes |  |
| `order_id` | anyOf(string (uuid4), null) | yes |  |
| `is_granted` | boolean | yes |  |
| `is_revoked` | boolean | yes |  |
| `error` | anyOf(`BenefitGrantError`, null) |  |  |
| `customer` | `CustomerPortalCustomer` | yes |  |
| `benefit` | `BenefitLicenseKeysSubscriber` | yes |  |
| `properties` | `BenefitGrantLicenseKeysProperties` | yes |  |

## CustomerBenefitGrantLicenseKeysUpdate

| Field | Type | Required | Description |
|---|---|---|---|
| `benefit_type` | string | yes |  |

## CustomerBenefitGrantMember

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `oauth_accounts` | object | yes |  |

## CustomerBenefitGrantMeterCredit

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `granted_at` | anyOf(string (date-time), null) | yes |  |
| `revoked_at` | anyOf(string (date-time), null) | yes |  |
| `customer_id` | string (uuid4) | yes |  |
| `member_id` | anyOf(string (uuid4), null) |  |  |
| `benefit_id` | string (uuid4) | yes |  |
| `subscription_id` | anyOf(string (uuid4), null) | yes |  |
| `order_id` | anyOf(string (uuid4), null) | yes |  |
| `is_granted` | boolean | yes |  |
| `is_revoked` | boolean | yes |  |
| `error` | anyOf(`BenefitGrantError`, null) |  |  |
| `customer` | `CustomerPortalCustomer` | yes |  |
| `benefit` | `BenefitMeterCreditSubscriber` | yes |  |
| `properties` | `BenefitGrantMeterCreditProperties` | yes |  |

## CustomerBenefitGrantMeterCreditUpdate

| Field | Type | Required | Description |
|---|---|---|---|
| `benefit_type` | string | yes |  |

## CustomerBenefitGrantSlackSharedChannel

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `granted_at` | anyOf(string (date-time), null) | yes |  |
| `revoked_at` | anyOf(string (date-time), null) | yes |  |
| `customer_id` | string (uuid4) | yes |  |
| `member_id` | anyOf(string (uuid4), null) |  |  |
| `benefit_id` | string (uuid4) | yes |  |
| `subscription_id` | anyOf(string (uuid4), null) | yes |  |
| `order_id` | anyOf(string (uuid4), null) | yes |  |
| `is_granted` | boolean | yes |  |
| `is_revoked` | boolean | yes |  |
| `error` | anyOf(`BenefitGrantError`, null) |  |  |
| `customer` | `CustomerPortalCustomer` | yes |  |
| `benefit` | `BenefitSlackSharedChannelSubscriber` | yes |  |
| `properties` | `BenefitGrantSlackSharedChannelProperties` | yes |  |

## CustomerBenefitGrantSlackSharedChannelPropertiesUpdate

| Field | Type | Required | Description |
|---|---|---|---|
| `invited_email` | string (email) | yes |  |

## CustomerBenefitGrantSlackSharedChannelUpdate

| Field | Type | Required | Description |
|---|---|---|---|
| `benefit_type` | string | yes |  |
| `properties` | `CustomerBenefitGrantSlackSharedChannelPropertiesUpdate` | yes |  |

## CustomerBenefitGrantSortProperty

Type: string enum: granted_at, -granted_at, type, -type, organization, -organization, product_benefit, -product_benefit

## CustomerBenefitGrantUpdate

Type: oneOf(`CustomerBenefitGrantDiscordUpdate`, `CustomerBenefitGrantGitHubRepositoryUpdate`, `CustomerBenefitGrantDownloadablesUpdate`, `CustomerBenefitGrantLicenseKeysUpdate`, `CustomerBenefitGrantCustomUpdate`, `CustomerBenefitGrantMeterCreditUpdate`, `CustomerBenefitGrantFeatureFlagUpdate`, `CustomerBenefitGrantSlackSharedChannelUpdate`)

## CustomerCancellationReason

Type: string enum: customer_service, low_quality, missing_features, switched_service, too_complex, too_expensive, unused, other

## CustomerCreate

Type: oneOf(`CustomerIndividualCreate`, `CustomerTeamCreate`)

## CustomerCreatedEvent

An event created by Polar when a customer is created.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `CustomerCreatedMetadata` | yes |  |

## CustomerCreatedMetadata

| Field | Type | Required | Description |
|---|---|---|---|
| `customer_id` | string | yes |  |
| `customer_email` | anyOf(string, null) | yes |  |
| `customer_name` | anyOf(string, null) | yes |  |
| `customer_external_id` | anyOf(string, null) | yes |  |

## CustomerCustomerMeter

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `customer_id` | string (uuid4) | yes | The ID of the customer. |
| `meter_id` | string (uuid4) | yes | The ID of the meter. |
| `consumed_units` | number | yes | The number of consumed units. |
| `credited_units` | integer | yes | The number of credited units. |
| `balance` | number | yes | The balance of the meter, i.e. the difference between credited and consumed units. |
| `meter` | `CustomerCustomerMeterMeter` | yes |  |

## CustomerCustomerMeterMeter

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `name` | string | yes | The name of the meter. Will be shown on customer's invoices and usage. |

## CustomerCustomerMeterSortProperty

Type: string enum: created_at, -created_at, modified_at, -modified_at, meter_id, -meter_id, meter_name, -meter_name, consumed_units, -consumed_units, credited_units, -credited_units

## CustomerCustomerSession

| Field | Type | Required | Description |
|---|---|---|---|
| `expires_at` | string (date-time) | yes |  |
| `return_url` | anyOf(string, null) | yes |  |

## CustomerDeletedEvent

An event created by Polar when a customer is deleted.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `CustomerDeletedMetadata` | yes |  |

## CustomerDeletedMetadata

| Field | Type | Required | Description |
|---|---|---|---|
| `customer_id` | string | yes |  |
| `customer_email` | anyOf(string, null) | yes |  |
| `customer_name` | anyOf(string, null) | yes |  |
| `customer_external_id` | anyOf(string, null) | yes |  |

## CustomerEmailUpdateRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `email` | string (email) | yes |  |

## CustomerEmailUpdateVerifyRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `token` | string | yes |  |

## CustomerEmailUpdateVerifyResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `token` | string | yes |  |

## CustomerIndividual

A customer in an organization.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the customer. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `metadata` | `MetadataOutputType` | yes |  |
| `external_id` | anyOf(string, null) |  | The ID of the customer in your system. This must be unique within the organization. Once set, it can't be updated. |
| `email` | string | yes | The email address of the customer. This must be unique within the organization. |
| `email_verified` | boolean | yes | Whether the customer email address is verified. The address is automatically verified when the customer accesses the customer portal using their email address. |
| `type` | string | yes | The type of customer. |
| `name` | anyOf(string, null) | yes | The name of the customer. |
| `billing_name` | anyOf(string, null) | yes | The name that should appear on the customer's invoices. Falls back to the customer name when not explicitly set. |
| `billing_address` | anyOf(`Address`, null) | yes |  |
| `tax_id` | anyOf(array of , null) | yes |  |
| `locale` | anyOf(string, null) |  |  |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the customer. |
| `default_payment_method_id` | anyOf(string (uuid4), null) |  | The ID of the customer's default payment method, if any. Use the payment methods endpoint to retrieve its details. |
| `deleted_at` | anyOf(string (date-time), null) | yes | Timestamp for when the customer was soft deleted. |
| `first_user_event_at` | anyOf(string (date-time), null) | yes | Timestamp of the first event ingested for this customer. Can predate `created_at`, and is null if no event was ever ingested. |
| `avatar_url` | anyOf(string, null) | yes |  |

## CustomerIndividualCreate

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `external_id` | anyOf(string, null) |  | The ID of the customer in your system. This must be unique within the organization. Once set, it can't be updated. |
| `name` | anyOf(string, null) |  |  |
| `billing_address` | anyOf(`AddressInput`, null) |  |  |
| `tax_id` | anyOf(string, null) |  |  |
| `locale` | anyOf(string, null) |  |  |
| `organization_id` | anyOf(string (uuid4), null) |  | The ID of the organization owning the customer. **Required unless you use an organization token.** |
| `owner` | anyOf(`MemberOwnerCreate`, null) |  | Optional owner member to create with the customer. If not provided, an owner member will be automatically created using the customer's email and name. |
| `type` | string |  |  |
| `email` | string (email) | yes | The email address of the customer. This must be unique within the organization. |

## CustomerMeter

An active customer meter, with current consumed and credited units.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `customer_id` | string (uuid4) | yes | The ID of the customer. |
| `meter_id` | string (uuid4) | yes | The ID of the meter. |
| `consumed_units` | number | yes | The number of consumed units. |
| `credited_units` | integer | yes | The number of credited units. |
| `balance` | number | yes | The balance of the meter, i.e. the difference between credited and consumed units. |
| `customer` | `Customer` | yes | The customer associated with this meter. |
| `meter` | `Meter` | yes | The meter associated with this customer. |

## CustomerMeterSortProperty

Type: string enum: created_at, -created_at, modified_at, -modified_at, customer_id, -customer_id, customer_name, -customer_name, meter_id, -meter_id, meter_name, -meter_name

## CustomerNotReady

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## CustomerOrder

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `status` | `OrderStatus` | yes |  |
| `paid` | boolean | yes | Whether the order has been paid for. |
| `subtotal_amount` | integer | yes | Amount in cents, before discounts and taxes. |
| `discount_amount` | integer | yes | Discount amount in cents. |
| `net_amount` | integer | yes | Amount in cents, after discounts but before taxes. |
| `tax_amount` | integer | yes | Sales tax amount in cents. |
| `total_amount` | integer | yes | Amount in cents, after discounts and taxes. |
| `applied_balance_amount` | integer | yes | Customer's balance amount applied to this invoice. Can increase the total amount paid, if the customer has a negative balance, or decrease it, if the customer has a positive balance.Amount in cents. |
| `due_amount` | integer | yes | Amount in cents that is due for this order. |
| `refunded_amount` | integer | yes | Amount refunded in cents. |
| `refunded_tax_amount` | integer | yes | Sales tax refunded in cents. |
| `currency` | string | yes |  |
| `billing_reason` | `OrderBillingReason` | yes |  |
| `billing_name` | anyOf(string, null) | yes | The name of the customer that should appear on the invoice. |
| `billing_address` | anyOf(`Address`, null) | yes |  |
| `invoice_number` | anyOf(string, null) | yes | The invoice number associated with this order. `null` while the order is in `draft` status; assigned at finalize. |
| `is_invoice_generated` | boolean | yes | Whether an invoice has been generated for this order. |
| `receipt_number` | anyOf(string, null) | yes | The receipt number for this order. Set once the order is paid for organizations with receipts enabled. When set, a downloadable receipt PDF can be obtained via the receipt endpoint. |
| `seats` | anyOf(integer, null) |  | Number of seats purchased (for seat-based one-time orders). |
| `units` | anyOf(integer, null) | yes | Number of units purchased (for unit-based pricing). |
| `customer_id` | string (uuid4) | yes |  |
| `product_id` | anyOf(string (uuid4), null) | yes |  |
| `discount_id` | anyOf(string (uuid4), null) | yes |  |
| `subscription_id` | anyOf(string (uuid4), null) | yes |  |
| `checkout_id` | anyOf(string (uuid4), null) | yes |  |
| `next_payment_attempt_at` | anyOf(string (date-time), null) |  | When the next automatic payment retry is scheduled. `null` if the order is not in dunning or all retries have been exhausted. |
| `product` | anyOf(`CustomerOrderProduct`, null) | yes |  |
| `subscription` | anyOf(`CustomerOrderSubscription`, null) | yes |  |
| `items` | array of `OrderItemSchema` | yes | Line items composing the order. |
| `description` | string | yes | A summary description of the order. |
| `refundable_amount` | integer | yes | Amount in cents that can still be refunded (net, before taxes). Accounts for any applied customer balance and previous refunds. |
| `refundable_tax_amount` | integer | yes | Sales tax in cents that would be refunded if the full refundable amount is refunded. |

## CustomerOrderInvoice

Order's invoice data.

| Field | Type | Required | Description |
|---|---|---|---|
| `url` | string | yes | The URL to the invoice. |

## CustomerOrderProduct

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `trial_interval` | anyOf(`TrialInterval`, null) | yes | The interval unit for the trial period. |
| `trial_interval_count` | anyOf(integer, null) | yes | The number of interval units for the trial period. |
| `name` | string | yes | The name of the product. |
| `description` | anyOf(string, null) | yes | The description of the product. |
| `visibility` | `ProductVisibility` | yes | The visibility of the product. |
| `recurring_interval` | anyOf(`RecurringInterval`, null) | yes | The recurring interval of the product. If `None`, the product is a one-time purchase. |
| `recurring_interval_count` | anyOf(integer, null) | yes | Number of interval units of the subscription. If this is set to 1 the charge will happen every interval (e.g. every month), if set to 2 it will be every other month, and so on. None for one-time products. |
| `meter_interval` | anyOf(`RecurringInterval`, null) | yes | The meter cycle of the product, independent of the billing interval. If `None`, metered concerns follow the billing interval. |
| `meter_interval_count` | anyOf(integer, null) | yes | Number of meter interval units. None when no meter cycle is set. |
| `is_recurring` | boolean | yes | Whether the product is a subscription. |
| `is_archived` | boolean | yes | Whether the product is archived and no longer available. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the product. |
| `prices` | array of oneOf(`LegacyRecurringProductPrice`, `ProductPrice`) | yes | List of prices for this product. |
| `benefits` | array of `BenefitPublic` | yes | List of benefits granted by the product. |
| `medias` | array of `ProductMediaFileRead` | yes | List of medias associated to the product. |
| `organization` | `CustomerOrganization` | yes |  |

## CustomerOrderReceipt

Order's receipt data.

| Field | Type | Required | Description |
|---|---|---|---|
| `url` | string | yes | The URL to the receipt PDF. |

## CustomerOrderSortProperty

Type: string enum: created_at, -created_at, amount, -amount, net_amount, -net_amount, product, -product, subscription, -subscription

## CustomerOrderSubscription

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `amount` | integer | yes | The amount of the subscription. |
| `currency` | string | yes | The currency of the subscription. |
| `recurring_interval` | `RecurringInterval` | yes | The interval at which the subscription recurs. |
| `recurring_interval_count` | integer | yes | Number of interval units of the subscription. If this is set to 1 the charge will happen every interval (e.g. every month), if set to 2 it will be every other month, and so on. |
| `status` | `SubscriptionStatus` | yes | The status of the subscription. |
| `current_period_start` | string (date-time) | yes | The start timestamp of the current billing period. |
| `current_period_end` | string (date-time) | yes | The end timestamp of the current billing period. |
| `current_meter_period_start` | anyOf(string (date-time), null) | yes | The start timestamp of the current meter period, if the product has a meter cycle set. Metered credits are granted and overage is settled on this cadence. |
| `current_meter_period_end` | anyOf(string (date-time), null) | yes | The end timestamp of the current meter period, if the product has a meter cycle set. This is when credits next renew. |
| `trial_start` | anyOf(string (date-time), null) | yes | The start timestamp of the trial period, if any. |
| `trial_end` | anyOf(string (date-time), null) | yes | The end timestamp of the trial period, if any. |
| `cancel_at_period_end` | boolean | yes | Whether the subscription will be canceled at the end of the current period. |
| `canceled_at` | anyOf(string (date-time), null) | yes | The timestamp when the subscription was canceled. The subscription might still be active if `cancel_at_period_end` is `true`. |
| `started_at` | anyOf(string (date-time), null) | yes | The timestamp when the subscription started. |
| `ends_at` | anyOf(string (date-time), null) | yes | The timestamp when the subscription will end. |
| `ended_at` | anyOf(string (date-time), null) | yes | The timestamp when the subscription ended. |
| `past_due_at` | anyOf(string (date-time), null) |  | The timestamp when the subscription entered `past_due` status. |
| `pause_at_period_end` | boolean | yes | Whether the subscription will be paused at the end of the current period. |
| `paused_at` | anyOf(string (date-time), null) | yes | The timestamp when the subscription was paused. |
| `resumes_at` | anyOf(string (date-time), null) | yes | The timestamp when a paused subscription is scheduled to automatically resume, if set. |
| `customer_id` | string (uuid4) | yes | The ID of the subscribed customer. |
| `product_id` | string (uuid4) | yes | The ID of the subscribed product. |
| `discount_id` | anyOf(string (uuid4), null) | yes | The ID of the applied discount, if any. |
| `checkout_id` | anyOf(string (uuid4), null) | yes |  |
| `seats` | anyOf(integer, null) |  | The number of seats for seat-based subscriptions. None for non-seat subscriptions. |
| `units` | anyOf(integer, null) | yes | The number of units for unit-based subscriptions. None for non-unit subscriptions. |
| `customer_cancellation_reason` | anyOf(`CustomerCancellationReason`, null) | yes |  |
| `customer_cancellation_comment` | anyOf(string, null) | yes |  |

## CustomerOrderUpdate

Schema to update an order.

| Field | Type | Required | Description |
|---|---|---|---|
| `billing_name` | anyOf(string, null) |  | The name of the customer that should appear on the invoice. |
| `billing_address` | anyOf(`AddressInput`, null) |  | The address of the customer that should appear on the invoice. Address fields used for tax calculation can only be updated on draft orders. |

## CustomerOrganization

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `name` | string | yes | Organization name shown in checkout, customer portal, emails etc. |
| `slug` | string | yes | Unique organization slug in checkout, customer portal and credit card statements. |
| `avatar_url` | anyOf(string, null) | yes | Avatar URL shown in checkout, customer portal, emails etc. |
| `proration_behavior` | `SubscriptionProrationBehavior` | yes | Proration behavior applied when customer updates their subscription from the portal. |
| `allow_customer_updates` | boolean | yes | Whether customers can update their subscriptions from the customer portal. |
| `customer_portal_settings` | `OrganizationCustomerPortalSettings` | yes | Settings related to the customer portal |
| `organization_features` | `CustomerOrganizationFeatureSettings` |  | Feature flags for the customer portal. |

## CustomerOrganizationData

Schema of an organization and related data for customer portal.

| Field | Type | Required | Description |
|---|---|---|---|
| `organization` | `CustomerOrganization` | yes |  |
| `products` | array of `CustomerProduct` | yes |  |

## CustomerOrganizationFeatureSettings

Feature flags exposed to the customer portal.

| Field | Type | Required | Description |
|---|---|---|---|
| `member_model_enabled` | boolean |  | Whether the member model is enabled for this organization. |
| `checkout_localization_enabled` | boolean |  | Whether localization is enabled for this organization. |

## CustomerPaymentMethod

Type: anyOf(`PaymentMethodCard`, `PaymentMethodKrCard`, `PaymentMethodGeneric`)

## CustomerPaymentMethodCard

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `processor` | `PaymentProcessor` | yes |  |
| `customer_id` | string (uuid4) | yes |  |
| `type` | string | yes |  |
| `method_metadata` | `PaymentMethodCardMetadata` | yes |  |
| `is_default` | boolean | yes | Whether this payment method is the customer's default payment method. |

## CustomerPaymentMethodConfirm

| Field | Type | Required | Description |
|---|---|---|---|
| `setup_intent_id` | string | yes |  |
| `set_default` | boolean | yes |  |

## CustomerPaymentMethodCreate

| Field | Type | Required | Description |
|---|---|---|---|
| `confirmation_token_id` | string | yes |  |
| `set_default` | boolean | yes |  |
| `return_url` | string | yes |  |

## CustomerPaymentMethodCreateRequiresActionResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `status` | string | yes |  |
| `client_secret` | string | yes |  |

## CustomerPaymentMethodCreateResponse

Type: oneOf(`CustomerPaymentMethodCreateSucceededResponse`, `CustomerPaymentMethodCreateRequiresActionResponse`)

## CustomerPaymentMethodCreateSucceededResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `status` | string | yes |  |
| `payment_method` | `CustomerPaymentMethod` | yes |  |

## CustomerPaymentMethodGeneric

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `processor` | `PaymentProcessor` | yes |  |
| `customer_id` | string (uuid4) | yes |  |
| `type` | string | yes |  |
| `is_default` | boolean | yes | Whether this payment method is the customer's default payment method. |

## CustomerPaymentMethodKrCard

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `processor` | `PaymentProcessor` | yes |  |
| `customer_id` | string (uuid4) | yes |  |
| `type` | string | yes |  |
| `method_metadata` | `PaymentMethodKrCardMetadata` | yes |  |
| `is_default` | boolean | yes | Whether this payment method is the customer's default payment method. |

## CustomerPortalCustomer

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `email` | anyOf(string, null) | yes |  |
| `email_verified` | boolean | yes |  |
| `name` | anyOf(string, null) | yes |  |
| `billing_name` | anyOf(string, null) | yes |  |
| `billing_address` | anyOf(`Address`, null) | yes |  |
| `tax_id` | anyOf(array of , null) | yes |  |
| `oauth_accounts` | object | yes |  |
| `default_payment_method_id` | anyOf(string (uuid4), null) |  |  |
| `type` | anyOf(`CustomerType`, null) |  |  |
| `locale` | anyOf(string, null) |  |  |

## CustomerPortalCustomerSettings

| Field | Type | Required | Description |
|---|---|---|---|
| `allow_email_change` | boolean |  |  |

## CustomerPortalCustomerUpdate

| Field | Type | Required | Description |
|---|---|---|---|
| `billing_name` | anyOf(string, null) |  |  |
| `billing_address` | anyOf(`AddressInput`, null) |  |  |
| `tax_id` | anyOf(string, null) |  |  |
| `default_payment_method_id` | anyOf(string (uuid4), null) |  |  |

## CustomerPortalMember

A member of the customer's team as seen in the customer portal.

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `email` | string | yes | The email address of the member. |
| `name` | anyOf(string, null) | yes | The name of the member. |
| `role` | `MemberRole` | yes | The role of the member within the team. |

## CustomerPortalMemberCreate

Schema for adding a new member to the customer's team.

| Field | Type | Required | Description |
|---|---|---|---|
| `email` | string (email) | yes | The email address of the new member. |
| `name` | anyOf(string, null) |  | The name of the new member (optional). |
| `role` | `MemberRole` |  | The role for the new member. Defaults to 'member'. |

## CustomerPortalMemberUpdate

Schema for updating a member in the customer portal.

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | anyOf(string, null) |  | The new name for the member. |
| `role` | anyOf(`MemberRole`, null) |  | The new role for the member. |

## CustomerPortalOAuthAccount

| Field | Type | Required | Description |
|---|---|---|---|
| `account_id` | string | yes |  |
| `account_username` | anyOf(string, null) | yes |  |

## CustomerPortalSubscriptionSettings

| Field | Type | Required | Description |
|---|---|---|---|
| `update_seats` | boolean | yes |  |
| `update_plan` | boolean | yes |  |
| `update_units` | boolean |  |  |
| `pause` | boolean |  |  |

## CustomerPortalUsageSettings

| Field | Type | Required | Description |
|---|---|---|---|
| `show` | boolean | yes |  |

## CustomerProduct

Schema of a product for customer portal.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `trial_interval` | anyOf(`TrialInterval`, null) | yes | The interval unit for the trial period. |
| `trial_interval_count` | anyOf(integer, null) | yes | The number of interval units for the trial period. |
| `name` | string | yes | The name of the product. |
| `description` | anyOf(string, null) | yes | The description of the product. |
| `visibility` | `ProductVisibility` | yes | The visibility of the product. |
| `recurring_interval` | anyOf(`RecurringInterval`, null) | yes | The recurring interval of the product. If `None`, the product is a one-time purchase. |
| `recurring_interval_count` | anyOf(integer, null) | yes | Number of interval units of the subscription. If this is set to 1 the charge will happen every interval (e.g. every month), if set to 2 it will be every other month, and so on. None for one-time products. |
| `meter_interval` | anyOf(`RecurringInterval`, null) | yes | The meter cycle of the product, independent of the billing interval. If `None`, metered concerns follow the billing interval. |
| `meter_interval_count` | anyOf(integer, null) | yes | Number of meter interval units. None when no meter cycle is set. |
| `is_recurring` | boolean | yes | Whether the product is a subscription. |
| `is_archived` | boolean | yes | Whether the product is archived and no longer available. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the product. |
| `prices` | array of oneOf(`LegacyRecurringProductPrice`, `ProductPrice`) | yes | List of available prices for this product. |
| `benefits` | array of `BenefitPublic` | yes | List of benefits granted by the product. |
| `medias` | array of `ProductMediaFileRead` | yes | The medias associated to the product. |

## CustomerSeat

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid) | yes | The seat ID |
| `subscription_id` | anyOf(string (uuid), null) | yes | The subscription ID (for recurring seats) |
| `order_id` | anyOf(string (uuid), null) | yes | The order ID (for one-time purchase seats) |
| `status` | `SeatStatus` | yes | Status of the seat |
| `customer_id` | anyOf(string (uuid), null) | yes | The billing customer ID (purchaser). |
| `member_id` | anyOf(string (uuid), null) | yes | The member ID of the seat occupant |
| `member` | anyOf(`Member`, null) | yes | The member associated with this seat |
| `email` | anyOf(string, null) | yes | Email of the seat member |
| `customer_email` | anyOf(string, null) | yes | The assigned customer email |
| `invitation_token_expires_at` | anyOf(string (date-time), null) | yes | When the invitation token expires |
| `claimed_at` | anyOf(string (date-time), null) | yes | When the seat was claimed |
| `revoked_at` | anyOf(string (date-time), null) | yes | When the seat was revoked |
| `seat_metadata` | anyOf(object, null) | yes | Additional metadata for the seat |

## CustomerSeatAssign

| Field | Type | Required | Description |
|---|---|---|---|
| `subscription_id` | anyOf(string (uuid), null) |  | Subscription ID. Required if neither order_id nor checkout_id is provided. |
| `order_id` | anyOf(string (uuid), null) |  | Order ID for one-time purchases. Required if subscription_id is not provided. |
| `email` | anyOf(string (email), null) |  | Email of the customer to assign the seat to |
| `external_customer_id` | anyOf(string, null) |  | External customer ID for the seat assignment |
| `customer_id` | anyOf(string (uuid), null) |  | Customer ID for the seat assignment |
| `external_member_id` | anyOf(string, null) |  | External member ID for the seat assignment. Can be used alone (lookup existing member) or with email (create/validate member). |
| `member_id` | anyOf(string (uuid), null) |  | Member ID for the seat assignment. |
| `metadata` | anyOf(object, null) |  | Additional metadata for the seat (max 10 keys, 1KB total) |
| `immediate_claim` | boolean |  | If true, the seat will be immediately claimed without sending an invitation email. API-only feature. |
| `checkout_id` | anyOf(string (uuid), null) |  | Checkout ID. Resolves to the subscription or order produced by the checkout. |

## CustomerSeatClaimResponse

Response after successfully claiming a seat.

| Field | Type | Required | Description |
|---|---|---|---|
| `seat` | `CustomerSeat` | yes | The claimed seat |
| `customer_session_token` | string | yes | Session token for immediate customer portal access |

## CustomerSession

A customer session that can be used to authenticate as a customer.

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `token` | string | yes |  |
| `expires_at` | string (date-time) | yes |  |
| `return_url` | anyOf(string, null) | yes |  |
| `customer_portal_url` | string | yes |  |
| `customer_id` | string (uuid4) | yes |  |
| `customer` | `Customer` | yes |  |

## CustomerSessionCustomerExternalIDCreate

Schema for creating a customer session using an external customer ID.

| Field | Type | Required | Description |
|---|---|---|---|
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member to create a session for. When not provided, the owner member of the customer will be used for individual customers. |
| `external_member_id` | anyOf(string, null) |  | External ID of the member to create a session for. Alternative to `member_id`. |
| `return_url` | anyOf(string (uri), null) |  | When set, a back button will be shown in the customer portal to return to this URL. |
| `external_customer_id` | string | yes | External ID of the customer to create a session for. |

## CustomerSessionCustomerIDCreate

Schema for creating a customer session using a customer ID.

| Field | Type | Required | Description |
|---|---|---|---|
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member to create a session for. When not provided, the owner member of the customer will be used for individual customers. |
| `external_member_id` | anyOf(string, null) |  | External ID of the member to create a session for. Alternative to `member_id`. |
| `return_url` | anyOf(string (uri), null) |  | When set, a back button will be shown in the customer portal to return to this URL. |
| `customer_id` | string (uuid4) | yes | ID of the customer to create a session for. |

## CustomerSortProperty

Type: string enum: created_at, -created_at, email, -email, name, -name

## CustomerState

Type: oneOf(`CustomerStateIndividual`, `CustomerStateTeam`)

## CustomerStateBenefitGrant

An active benefit grant for a customer.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the grant. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `granted_at` | string (date-time) | yes | The timestamp when the benefit was granted. |
| `benefit_id` | string (uuid4) | yes | The ID of the benefit concerned by this grant. |
| `benefit_type` | `BenefitType` | yes | The type of the benefit concerned by this grant. |
| `benefit_metadata` | `MetadataOutputType` | yes | The metadata of the benefit concerned by this grant. |
| `properties` | anyOf(`BenefitGrantDiscordProperties`, `BenefitGrantGitHubRepositoryProperties`, `BenefitGrantDownloadablesProperties`, `BenefitGrantLicenseKeysProperties`, `BenefitGrantCustomProperties`, `BenefitGrantFeatureFlagProperties`, `BenefitGrantSlackSharedChannelProperties`) | yes |  |

## CustomerStateIndividual

A customer along with additional state information:

* Active subscriptions
* Granted benefits
* Active meters

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the customer. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `metadata` | `MetadataOutputType` | yes |  |
| `external_id` | anyOf(string, null) |  | The ID of the customer in your system. This must be unique within the organization. Once set, it can't be updated. |
| `email` | string | yes | The email address of the customer. This must be unique within the organization. |
| `email_verified` | boolean | yes | Whether the customer email address is verified. The address is automatically verified when the customer accesses the customer portal using their email address. |
| `type` | string | yes | The type of customer. |
| `name` | anyOf(string, null) | yes | The name of the customer. |
| `billing_name` | anyOf(string, null) | yes | The name that should appear on the customer's invoices. Falls back to the customer name when not explicitly set. |
| `billing_address` | anyOf(`Address`, null) | yes |  |
| `tax_id` | anyOf(array of , null) | yes |  |
| `locale` | anyOf(string, null) |  |  |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the customer. |
| `default_payment_method_id` | anyOf(string (uuid4), null) |  | The ID of the customer's default payment method, if any. Use the payment methods endpoint to retrieve its details. |
| `deleted_at` | anyOf(string (date-time), null) | yes | Timestamp for when the customer was soft deleted. |
| `first_user_event_at` | anyOf(string (date-time), null) | yes | Timestamp of the first event ingested for this customer. Can predate `created_at`, and is null if no event was ever ingested. |
| `avatar_url` | anyOf(string, null) | yes |  |
| `active_subscriptions` | array of `CustomerStateSubscription` | yes | The customer's active subscriptions. |
| `granted_benefits` | array of `CustomerStateBenefitGrant` | yes | The customer's active benefit grants. |
| `active_meters` | array of `CustomerStateMeter` | yes | The customer's active meters. |

## CustomerStateMeter

An active meter for a customer, with latest consumed and credited units.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `meter_id` | string (uuid4) | yes | The ID of the meter. |
| `consumed_units` | number | yes | The number of consumed units. |
| `credited_units` | integer | yes | The number of credited units. |
| `balance` | number | yes | The balance of the meter, i.e. the difference between credited and consumed units. |

## CustomerStateSubscription

An active customer subscription.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the subscription. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `custom_field_data` | object |  | Key-value object storing custom field values. |
| `metadata` | `MetadataOutputType` | yes |  |
| `status` | string enum: active, trialing | yes |  |
| `amount` | integer | yes | The amount of the subscription. |
| `currency` | string | yes | The currency of the subscription. |
| `recurring_interval` | `RecurringInterval` | yes | The interval at which the subscription recurs. |
| `current_period_start` | string (date-time) | yes | The start timestamp of the current billing period. |
| `current_period_end` | string (date-time) | yes | The end timestamp of the current billing period. |
| `trial_start` | anyOf(string (date-time), null) | yes | The start timestamp of the trial period, if any. |
| `trial_end` | anyOf(string (date-time), null) | yes | The end timestamp of the trial period, if any. |
| `cancel_at_period_end` | boolean | yes | Whether the subscription will be canceled at the end of the current period. |
| `canceled_at` | anyOf(string (date-time), null) | yes | The timestamp when the subscription was canceled. The subscription might still be active if `cancel_at_period_end` is `true`. |
| `started_at` | anyOf(string (date-time), null) | yes | The timestamp when the subscription started. |
| `ends_at` | anyOf(string (date-time), null) | yes | The timestamp when the subscription will end. |
| `product_id` | string (uuid4) | yes | The ID of the subscribed product. |
| `discount_id` | anyOf(string (uuid4), null) | yes | The ID of the applied discount, if any. |
| `seats` | anyOf(integer, null) | yes | The number of seats for seat-based subscriptions. None for non-seat subscriptions. |
| `units` | anyOf(integer, null) | yes | The number of units for unit-based subscriptions. None for non-unit subscriptions. |
| `meters` | array of `CustomerStateSubscriptionMeter` | yes | List of meters associated with the subscription. |

## CustomerStateSubscriptionMeter

Current consumption and spending for a subscription meter.

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `consumed_units` | number | yes | The number of consumed units so far in this billing period. |
| `credited_units` | integer | yes | The number of credited units so far in this billing period. |
| `amount` | integer | yes | The amount due in cents so far in this billing period. |
| `meter_id` | string (uuid4) | yes | The ID of the meter. |

## CustomerStateTeam

A team customer along with additional state information:

* Active subscriptions
* Granted benefits
* Active meters

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the customer. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `metadata` | `MetadataOutputType` | yes |  |
| `external_id` | anyOf(string, null) |  | The ID of the customer in your system. This must be unique within the organization. Once set, it can't be updated. |
| `email` | anyOf(string, null) |  | The email address of the customer. This must be unique within the organization. |
| `email_verified` | boolean | yes | Whether the customer email address is verified. The address is automatically verified when the customer accesses the customer portal using their email address. |
| `type` | string | yes | The type of customer. Team customers can have multiple members. |
| `name` | anyOf(string, null) | yes | The name of the customer. |
| `billing_name` | anyOf(string, null) | yes | The name that should appear on the customer's invoices. Falls back to the customer name when not explicitly set. |
| `billing_address` | anyOf(`Address`, null) | yes |  |
| `tax_id` | anyOf(array of , null) | yes |  |
| `locale` | anyOf(string, null) |  |  |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the customer. |
| `default_payment_method_id` | anyOf(string (uuid4), null) |  | The ID of the customer's default payment method, if any. Use the payment methods endpoint to retrieve its details. |
| `deleted_at` | anyOf(string (date-time), null) | yes | Timestamp for when the customer was soft deleted. |
| `first_user_event_at` | anyOf(string (date-time), null) | yes | Timestamp of the first event ingested for this customer. Can predate `created_at`, and is null if no event was ever ingested. |
| `avatar_url` | anyOf(string, null) | yes |  |
| `active_subscriptions` | array of `CustomerStateSubscription` | yes | The customer's active subscriptions. |
| `granted_benefits` | array of `CustomerStateBenefitGrant` | yes | The customer's active benefit grants. |
| `active_meters` | array of `CustomerStateMeter` | yes | The customer's active meters. |

## CustomerSubscription

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `amount` | integer | yes | The amount of the subscription. |
| `currency` | string | yes | The currency of the subscription. |
| `recurring_interval` | `RecurringInterval` | yes | The interval at which the subscription recurs. |
| `recurring_interval_count` | integer | yes | Number of interval units of the subscription. If this is set to 1 the charge will happen every interval (e.g. every month), if set to 2 it will be every other month, and so on. |
| `status` | `SubscriptionStatus` | yes | The status of the subscription. |
| `current_period_start` | string (date-time) | yes | The start timestamp of the current billing period. |
| `current_period_end` | string (date-time) | yes | The end timestamp of the current billing period. |
| `current_meter_period_start` | anyOf(string (date-time), null) | yes | The start timestamp of the current meter period, if the product has a meter cycle set. Metered credits are granted and overage is settled on this cadence. |
| `current_meter_period_end` | anyOf(string (date-time), null) | yes | The end timestamp of the current meter period, if the product has a meter cycle set. This is when credits next renew. |
| `trial_start` | anyOf(string (date-time), null) | yes | The start timestamp of the trial period, if any. |
| `trial_end` | anyOf(string (date-time), null) | yes | The end timestamp of the trial period, if any. |
| `cancel_at_period_end` | boolean | yes | Whether the subscription will be canceled at the end of the current period. |
| `canceled_at` | anyOf(string (date-time), null) | yes | The timestamp when the subscription was canceled. The subscription might still be active if `cancel_at_period_end` is `true`. |
| `started_at` | anyOf(string (date-time), null) | yes | The timestamp when the subscription started. |
| `ends_at` | anyOf(string (date-time), null) | yes | The timestamp when the subscription will end. |
| `ended_at` | anyOf(string (date-time), null) | yes | The timestamp when the subscription ended. |
| `past_due_at` | anyOf(string (date-time), null) |  | The timestamp when the subscription entered `past_due` status. |
| `pause_at_period_end` | boolean | yes | Whether the subscription will be paused at the end of the current period. |
| `paused_at` | anyOf(string (date-time), null) | yes | The timestamp when the subscription was paused. |
| `resumes_at` | anyOf(string (date-time), null) | yes | The timestamp when a paused subscription is scheduled to automatically resume, if set. |
| `customer_id` | string (uuid4) | yes | The ID of the subscribed customer. |
| `product_id` | string (uuid4) | yes | The ID of the subscribed product. |
| `discount_id` | anyOf(string (uuid4), null) | yes | The ID of the applied discount, if any. |
| `checkout_id` | anyOf(string (uuid4), null) | yes |  |
| `seats` | anyOf(integer, null) |  | The number of seats for seat-based subscriptions. None for non-seat subscriptions. |
| `units` | anyOf(integer, null) | yes | The number of units for unit-based subscriptions. None for non-unit subscriptions. |
| `customer_cancellation_reason` | anyOf(`CustomerCancellationReason`, null) | yes |  |
| `customer_cancellation_comment` | anyOf(string, null) | yes |  |
| `product` | `CustomerSubscriptionProduct` | yes |  |
| `prices` | array of oneOf(`LegacyRecurringProductPrice`, `ProductPrice`) | yes | List of enabled prices for the subscription. |
| `meters` | array of `CustomerSubscriptionMeter` | yes | List of meters associated with the subscription. |
| `pending_update` | anyOf(`PendingSubscriptionUpdate`, null) | yes | Pending subscription update that will be applied at the beginning of the next period. If `null`, there is no pending update. |

## CustomerSubscriptionCancel

| Field | Type | Required | Description |
|---|---|---|---|
| `cancel_at_period_end` | anyOf(boolean, null) |  | Cancel an active subscription once the current period ends. Or uncancel a subscription currently set to be revoked at period end. |
| `cancellation_reason` | anyOf(`CustomerCancellationReason`, null) |  | Customers reason for cancellation. * `too_expensive`: Too expensive for the customer. * `missing_features`: Customer is missing certain features. * `switched_service`: Customer switched to another service. * `unused`: Customer is not using it enough. * `customer_service`: Customer is not satisfied with the customer service. * `low_quality`: Customer is unhappy with the quality. * `too_complex`: Customer considers the service too complicated. * `other`: Other reason(s). |
| `cancellation_comment` | anyOf(string, null) |  | Customer feedback and why they decided to cancel. |

## CustomerSubscriptionMeter

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `consumed_units` | number | yes | The number of consumed units so far in this billing period. |
| `credited_units` | integer | yes | The number of credited units so far in this billing period. |
| `amount` | integer | yes | The amount due in cents so far in this billing period. |
| `meter_id` | string (uuid4) | yes | The ID of the meter. |
| `meter` | `CustomerSubscriptionMeterMeter` | yes |  |

## CustomerSubscriptionMeterMeter

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `name` | string | yes | The name of the meter. Will be shown on customer's invoices and usage. |

## CustomerSubscriptionPause

| Field | Type | Required | Description |
|---|---|---|---|
| `pause_at_period_end` | boolean | yes | Pause an active subscription at the end of the current period. Or cancel a scheduled pause on a subscription set to be paused at period end. |
| `resumes_at` | anyOf(string (date-time), null) |  | Date at which the paused subscription should automatically resume. If not set, it stays paused until resumed. Must be after the current period end. |

## CustomerSubscriptionProduct

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `trial_interval` | anyOf(`TrialInterval`, null) | yes | The interval unit for the trial period. |
| `trial_interval_count` | anyOf(integer, null) | yes | The number of interval units for the trial period. |
| `name` | string | yes | The name of the product. |
| `description` | anyOf(string, null) | yes | The description of the product. |
| `visibility` | `ProductVisibility` | yes | The visibility of the product. |
| `recurring_interval` | anyOf(`RecurringInterval`, null) | yes | The recurring interval of the product. If `None`, the product is a one-time purchase. |
| `recurring_interval_count` | anyOf(integer, null) | yes | Number of interval units of the subscription. If this is set to 1 the charge will happen every interval (e.g. every month), if set to 2 it will be every other month, and so on. None for one-time products. |
| `meter_interval` | anyOf(`RecurringInterval`, null) | yes | The meter cycle of the product, independent of the billing interval. If `None`, metered concerns follow the billing interval. |
| `meter_interval_count` | anyOf(integer, null) | yes | Number of meter interval units. None when no meter cycle is set. |
| `is_recurring` | boolean | yes | Whether the product is a subscription. |
| `is_archived` | boolean | yes | Whether the product is archived and no longer available. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the product. |
| `prices` | array of oneOf(`LegacyRecurringProductPrice`, `ProductPrice`) | yes | List of prices for this product. |
| `benefits` | array of `BenefitPublic` | yes | List of benefits granted by the product. |
| `medias` | array of `ProductMediaFileRead` | yes | List of medias associated to the product. |
| `organization` | `CustomerOrganization` | yes |  |

## CustomerSubscriptionResume

| Field | Type | Required | Description |
|---|---|---|---|
| `resume` | boolean | yes | Resume a paused subscription immediately, starting a new billing period and charging the customer. |

## CustomerSubscriptionSortProperty

Type: string enum: started_at, -started_at, amount, -amount, status, -status, organization, -organization, product, -product

## CustomerSubscriptionUpdate

Type: anyOf(`CustomerSubscriptionUpdateProduct`, `CustomerSubscriptionUpdateSeats`, `CustomerSubscriptionUpdateUnits`, `CustomerSubscriptionCancel`, `CustomerSubscriptionPause`, `CustomerSubscriptionResume`, `CustomerSubscriptionUpdateClear`)

## CustomerSubscriptionUpdateClear

| Field | Type | Required | Description |
|---|---|---|---|
| `pending_update` | null | yes | Clear the pending subscription update. |

## CustomerSubscriptionUpdateProduct

| Field | Type | Required | Description |
|---|---|---|---|
| `product_id` | string (uuid4) | yes | Update subscription to another product. |

## CustomerSubscriptionUpdateSeats

| Field | Type | Required | Description |
|---|---|---|---|
| `seats` | integer | yes | Update the number of seats for this subscription. |

## CustomerSubscriptionUpdateUnits

| Field | Type | Required | Description |
|---|---|---|---|
| `units` | integer | yes | Update the number of units for this subscription. |

## CustomerTeam

A team customer in an organization.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the customer. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `metadata` | `MetadataOutputType` | yes |  |
| `external_id` | anyOf(string, null) |  | The ID of the customer in your system. This must be unique within the organization. Once set, it can't be updated. |
| `email` | anyOf(string, null) |  | The email address of the customer. This must be unique within the organization. |
| `email_verified` | boolean | yes | Whether the customer email address is verified. The address is automatically verified when the customer accesses the customer portal using their email address. |
| `type` | string | yes | The type of customer. Team customers can have multiple members. |
| `name` | anyOf(string, null) | yes | The name of the customer. |
| `billing_name` | anyOf(string, null) | yes | The name that should appear on the customer's invoices. Falls back to the customer name when not explicitly set. |
| `billing_address` | anyOf(`Address`, null) | yes |  |
| `tax_id` | anyOf(array of , null) | yes |  |
| `locale` | anyOf(string, null) |  |  |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the customer. |
| `default_payment_method_id` | anyOf(string (uuid4), null) |  | The ID of the customer's default payment method, if any. Use the payment methods endpoint to retrieve its details. |
| `deleted_at` | anyOf(string (date-time), null) | yes | Timestamp for when the customer was soft deleted. |
| `first_user_event_at` | anyOf(string (date-time), null) | yes | Timestamp of the first event ingested for this customer. Can predate `created_at`, and is null if no event was ever ingested. |
| `avatar_url` | anyOf(string, null) | yes |  |

## CustomerTeamCreate

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `external_id` | anyOf(string, null) |  | The ID of the customer in your system. This must be unique within the organization. Once set, it can't be updated. |
| `name` | anyOf(string, null) |  |  |
| `billing_address` | anyOf(`AddressInput`, null) |  |  |
| `tax_id` | anyOf(string, null) |  |  |
| `locale` | anyOf(string, null) |  |  |
| `organization_id` | anyOf(string (uuid4), null) |  | The ID of the organization owning the customer. **Required unless you use an organization token.** |
| `owner` | anyOf(`MemberOwnerCreate`, null) |  | Optional owner member to create with the customer. If not provided, an owner member will be automatically created using the customer's email and name. |
| `type` | string | yes |  |
| `email` | anyOf(string (email), null) |  | The email address of the team customer. Optional for team customers — if omitted, an owner with an email must be provided. |

## CustomerType

Type: string enum: individual, team

## CustomerUpdate

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `email` | anyOf(string (email), null) |  | The email address of the customer. This must be unique within the organization. |
| `name` | anyOf(string, null) |  |  |
| `billing_address` | anyOf(`AddressInput`, null) |  |  |
| `tax_id` | anyOf(string, null) |  |  |
| `locale` | anyOf(string, null) |  |  |
| `external_id` | anyOf(string, null) |  | The ID of the customer in your system. This must be unique within the organization. Once set, it can't be updated. |
| `type` | anyOf(`CustomerType`, null) |  | The customer type. Can only be upgraded from 'individual' to 'team', never downgraded. |

## CustomerUpdateExternalID

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `email` | anyOf(string (email), null) |  | The email address of the customer. This must be unique within the organization. |
| `name` | anyOf(string, null) |  |  |
| `billing_address` | anyOf(`AddressInput`, null) |  |  |
| `tax_id` | anyOf(string, null) |  |  |
| `locale` | anyOf(string, null) |  |  |

## CustomerUpdatedEvent

An event created by Polar when a customer is updated.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `CustomerUpdatedMetadata` | yes |  |

## CustomerUpdatedFields

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | anyOf(string, null) |  |  |
| `billing_name` | anyOf(string, null) |  |  |
| `email` | anyOf(string, null) |  |  |
| `billing_address` | anyOf(`AddressDict`, null) |  |  |
| `tax_id` | anyOf(string, null) |  |  |
| `metadata` | anyOf(object, null) |  |  |

## CustomerUpdatedMetadata

| Field | Type | Required | Description |
|---|---|---|---|
| `customer_id` | string | yes |  |
| `customer_email` | anyOf(string, null) | yes |  |
| `customer_name` | anyOf(string, null) | yes |  |
| `customer_external_id` | anyOf(string, null) | yes |  |
| `updated_fields` | `CustomerUpdatedFields` | yes |  |

## Discount

Type: oneOf(`DiscountFixedOnceForeverDuration`, `DiscountFixedRepeatDuration`, `DiscountPercentageOnceForeverDuration`, `DiscountPercentageRepeatDuration`)

## DiscountCreate

Type: oneOf(`DiscountFixedCreate`, `DiscountPercentageCreate`)

## DiscountDuration

Type: string enum: once, forever, repeating

## DiscountFixedCreate

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `name` | string | yes | Name of the discount. Will be displayed to the customer when the discount is applied. |
| `code` | anyOf(string, null) |  | Code customers can use to apply the discount during checkout. Must be between 3 and 256 characters long and contain only alphanumeric characters.If not provided, the discount can only be applied via the API. |
| `starts_at` | anyOf(string (date-time), null) |  | Optional timestamp after which the discount is redeemable. |
| `ends_at` | anyOf(string (date-time), null) |  | Optional timestamp after which the discount is no longer redeemable. |
| `max_redemptions` | anyOf(integer, null) |  | Optional maximum number of times the discount can be redeemed. |
| `max_redemptions_per_customer` | anyOf(integer, null) |  | Optional maximum number of times the discount can be redeemed by a single customer. |
| `products` | anyOf(array of string (uuid4), null) |  |  |
| `organization_id` | anyOf(string (uuid4), null) |  | The ID of the organization owning the discount. **Required unless you use an organization token.** |
| `type` | string |  |  |
| `duration` | `DiscountDuration` | yes | For subscriptions, determines if the discount should be applied once on the first invoice, forever, or for a certain number of months determined by `duration_in_months`. |
| `duration_in_months` | anyOf(integer, null) |  | Number of months the discount should be applied. Required when `duration` is `repeating`. Must be omitted otherwise. For this to work on yearly pricing, you should multiply this by 12. For example, to apply the discount for 2 years, set this to 24. |
| `amounts` | anyOf(object, null) |  |  |
| `amount` | anyOf(integer, null) |  |  |
| `currency` | anyOf(`PresentmentCurrency`, null) |  |  |

## DiscountFixedOnceForeverDuration

Schema for a fixed amount discount that is applied once or forever.

| Field | Type | Required | Description |
|---|---|---|---|
| `duration` | `DiscountDuration` | yes |  |
| `type` | `DiscountType` | yes |  |
| `amount` | integer | yes |  |
| `currency` | string | yes |  |
| `amounts` | object | yes | Map of currency to fixed amount to discount from the total. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `metadata` | `MetadataOutputType` | yes |  |
| `name` | string | yes | Name of the discount. Will be displayed to the customer when the discount is applied. |
| `code` | anyOf(string, null) | yes | Code customers can use to apply the discount during checkout. |
| `starts_at` | anyOf(string (date-time), null) | yes | Timestamp after which the discount is redeemable. |
| `ends_at` | anyOf(string (date-time), null) | yes | Timestamp after which the discount is no longer redeemable. |
| `max_redemptions` | anyOf(integer, null) | yes | Maximum number of times the discount can be redeemed. |
| `max_redemptions_per_customer` | anyOf(integer, null) | yes | Maximum number of times the discount can be redeemed by a single customer. |
| `redemptions_count` | integer | yes | Number of times the discount has been redeemed. |
| `organization_id` | string (uuid4) | yes | The organization ID. |
| `products` | array of `DiscountProduct` | yes |  |

## DiscountFixedOnceForeverDurationBase

| Field | Type | Required | Description |
|---|---|---|---|
| `duration` | `DiscountDuration` | yes |  |
| `type` | `DiscountType` | yes |  |
| `amount` | integer | yes |  |
| `currency` | string | yes |  |
| `amounts` | object | yes | Map of currency to fixed amount to discount from the total. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `metadata` | `MetadataOutputType` | yes |  |
| `name` | string | yes | Name of the discount. Will be displayed to the customer when the discount is applied. |
| `code` | anyOf(string, null) | yes | Code customers can use to apply the discount during checkout. |
| `starts_at` | anyOf(string (date-time), null) | yes | Timestamp after which the discount is redeemable. |
| `ends_at` | anyOf(string (date-time), null) | yes | Timestamp after which the discount is no longer redeemable. |
| `max_redemptions` | anyOf(integer, null) | yes | Maximum number of times the discount can be redeemed. |
| `max_redemptions_per_customer` | anyOf(integer, null) | yes | Maximum number of times the discount can be redeemed by a single customer. |
| `redemptions_count` | integer | yes | Number of times the discount has been redeemed. |
| `organization_id` | string (uuid4) | yes | The organization ID. |

## DiscountFixedRepeatDuration

Schema for a fixed amount discount that is applied on every invoice
for a certain number of months.

| Field | Type | Required | Description |
|---|---|---|---|
| `duration` | `DiscountDuration` | yes |  |
| `duration_in_months` | integer | yes |  |
| `type` | `DiscountType` | yes |  |
| `amount` | integer | yes |  |
| `currency` | string | yes |  |
| `amounts` | object | yes | Map of currency to fixed amount to discount from the total. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `metadata` | `MetadataOutputType` | yes |  |
| `name` | string | yes | Name of the discount. Will be displayed to the customer when the discount is applied. |
| `code` | anyOf(string, null) | yes | Code customers can use to apply the discount during checkout. |
| `starts_at` | anyOf(string (date-time), null) | yes | Timestamp after which the discount is redeemable. |
| `ends_at` | anyOf(string (date-time), null) | yes | Timestamp after which the discount is no longer redeemable. |
| `max_redemptions` | anyOf(integer, null) | yes | Maximum number of times the discount can be redeemed. |
| `max_redemptions_per_customer` | anyOf(integer, null) | yes | Maximum number of times the discount can be redeemed by a single customer. |
| `redemptions_count` | integer | yes | Number of times the discount has been redeemed. |
| `organization_id` | string (uuid4) | yes | The organization ID. |
| `products` | array of `DiscountProduct` | yes |  |

## DiscountFixedRepeatDurationBase

| Field | Type | Required | Description |
|---|---|---|---|
| `duration` | `DiscountDuration` | yes |  |
| `duration_in_months` | integer | yes |  |
| `type` | `DiscountType` | yes |  |
| `amount` | integer | yes |  |
| `currency` | string | yes |  |
| `amounts` | object | yes | Map of currency to fixed amount to discount from the total. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `metadata` | `MetadataOutputType` | yes |  |
| `name` | string | yes | Name of the discount. Will be displayed to the customer when the discount is applied. |
| `code` | anyOf(string, null) | yes | Code customers can use to apply the discount during checkout. |
| `starts_at` | anyOf(string (date-time), null) | yes | Timestamp after which the discount is redeemable. |
| `ends_at` | anyOf(string (date-time), null) | yes | Timestamp after which the discount is no longer redeemable. |
| `max_redemptions` | anyOf(integer, null) | yes | Maximum number of times the discount can be redeemed. |
| `max_redemptions_per_customer` | anyOf(integer, null) | yes | Maximum number of times the discount can be redeemed by a single customer. |
| `redemptions_count` | integer | yes | Number of times the discount has been redeemed. |
| `organization_id` | string (uuid4) | yes | The organization ID. |

## DiscountPercentageCreate

Schema to create a percentage discount.

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `name` | string | yes | Name of the discount. Will be displayed to the customer when the discount is applied. |
| `code` | anyOf(string, null) |  | Code customers can use to apply the discount during checkout. Must be between 3 and 256 characters long and contain only alphanumeric characters.If not provided, the discount can only be applied via the API. |
| `starts_at` | anyOf(string (date-time), null) |  | Optional timestamp after which the discount is redeemable. |
| `ends_at` | anyOf(string (date-time), null) |  | Optional timestamp after which the discount is no longer redeemable. |
| `max_redemptions` | anyOf(integer, null) |  | Optional maximum number of times the discount can be redeemed. |
| `max_redemptions_per_customer` | anyOf(integer, null) |  | Optional maximum number of times the discount can be redeemed by a single customer. |
| `products` | anyOf(array of string (uuid4), null) |  |  |
| `organization_id` | anyOf(string (uuid4), null) |  | The ID of the organization owning the discount. **Required unless you use an organization token.** |
| `type` | string |  |  |
| `duration` | `DiscountDuration` | yes | For subscriptions, determines if the discount should be applied once on the first invoice, forever, or for a certain number of months determined by `duration_in_months`. |
| `duration_in_months` | anyOf(integer, null) |  | Number of months the discount should be applied. Required when `duration` is `repeating`. Must be omitted otherwise. For this to work on yearly pricing, you should multiply this by 12. For example, to apply the discount for 2 years, set this to 24. |
| `basis_points` | integer | yes | Discount percentage in basis points. A basis point is 1/100th of a percent. For example, to create a 25.5% discount, set this to 2550. |

## DiscountPercentageOnceForeverDuration

Schema for a percentage discount that is applied once or forever.

| Field | Type | Required | Description |
|---|---|---|---|
| `duration` | `DiscountDuration` | yes |  |
| `type` | `DiscountType` | yes |  |
| `basis_points` | integer | yes | Discount percentage in basis points. A basis point is 1/100th of a percent. For example, 1000 basis points equals a 10% discount. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `metadata` | `MetadataOutputType` | yes |  |
| `name` | string | yes | Name of the discount. Will be displayed to the customer when the discount is applied. |
| `code` | anyOf(string, null) | yes | Code customers can use to apply the discount during checkout. |
| `starts_at` | anyOf(string (date-time), null) | yes | Timestamp after which the discount is redeemable. |
| `ends_at` | anyOf(string (date-time), null) | yes | Timestamp after which the discount is no longer redeemable. |
| `max_redemptions` | anyOf(integer, null) | yes | Maximum number of times the discount can be redeemed. |
| `max_redemptions_per_customer` | anyOf(integer, null) | yes | Maximum number of times the discount can be redeemed by a single customer. |
| `redemptions_count` | integer | yes | Number of times the discount has been redeemed. |
| `organization_id` | string (uuid4) | yes | The organization ID. |
| `products` | array of `DiscountProduct` | yes |  |

## DiscountPercentageOnceForeverDurationBase

| Field | Type | Required | Description |
|---|---|---|---|
| `duration` | `DiscountDuration` | yes |  |
| `type` | `DiscountType` | yes |  |
| `basis_points` | integer | yes | Discount percentage in basis points. A basis point is 1/100th of a percent. For example, 1000 basis points equals a 10% discount. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `metadata` | `MetadataOutputType` | yes |  |
| `name` | string | yes | Name of the discount. Will be displayed to the customer when the discount is applied. |
| `code` | anyOf(string, null) | yes | Code customers can use to apply the discount during checkout. |
| `starts_at` | anyOf(string (date-time), null) | yes | Timestamp after which the discount is redeemable. |
| `ends_at` | anyOf(string (date-time), null) | yes | Timestamp after which the discount is no longer redeemable. |
| `max_redemptions` | anyOf(integer, null) | yes | Maximum number of times the discount can be redeemed. |
| `max_redemptions_per_customer` | anyOf(integer, null) | yes | Maximum number of times the discount can be redeemed by a single customer. |
| `redemptions_count` | integer | yes | Number of times the discount has been redeemed. |
| `organization_id` | string (uuid4) | yes | The organization ID. |

## DiscountPercentageRepeatDuration

Schema for a percentage discount that is applied on every invoice
for a certain number of months.

| Field | Type | Required | Description |
|---|---|---|---|
| `duration` | `DiscountDuration` | yes |  |
| `duration_in_months` | integer | yes |  |
| `type` | `DiscountType` | yes |  |
| `basis_points` | integer | yes | Discount percentage in basis points. A basis point is 1/100th of a percent. For example, 1000 basis points equals a 10% discount. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `metadata` | `MetadataOutputType` | yes |  |
| `name` | string | yes | Name of the discount. Will be displayed to the customer when the discount is applied. |
| `code` | anyOf(string, null) | yes | Code customers can use to apply the discount during checkout. |
| `starts_at` | anyOf(string (date-time), null) | yes | Timestamp after which the discount is redeemable. |
| `ends_at` | anyOf(string (date-time), null) | yes | Timestamp after which the discount is no longer redeemable. |
| `max_redemptions` | anyOf(integer, null) | yes | Maximum number of times the discount can be redeemed. |
| `max_redemptions_per_customer` | anyOf(integer, null) | yes | Maximum number of times the discount can be redeemed by a single customer. |
| `redemptions_count` | integer | yes | Number of times the discount has been redeemed. |
| `organization_id` | string (uuid4) | yes | The organization ID. |
| `products` | array of `DiscountProduct` | yes |  |

## DiscountPercentageRepeatDurationBase

| Field | Type | Required | Description |
|---|---|---|---|
| `duration` | `DiscountDuration` | yes |  |
| `duration_in_months` | integer | yes |  |
| `type` | `DiscountType` | yes |  |
| `basis_points` | integer | yes | Discount percentage in basis points. A basis point is 1/100th of a percent. For example, 1000 basis points equals a 10% discount. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `metadata` | `MetadataOutputType` | yes |  |
| `name` | string | yes | Name of the discount. Will be displayed to the customer when the discount is applied. |
| `code` | anyOf(string, null) | yes | Code customers can use to apply the discount during checkout. |
| `starts_at` | anyOf(string (date-time), null) | yes | Timestamp after which the discount is redeemable. |
| `ends_at` | anyOf(string (date-time), null) | yes | Timestamp after which the discount is no longer redeemable. |
| `max_redemptions` | anyOf(integer, null) | yes | Maximum number of times the discount can be redeemed. |
| `max_redemptions_per_customer` | anyOf(integer, null) | yes | Maximum number of times the discount can be redeemed by a single customer. |
| `redemptions_count` | integer | yes | Number of times the discount has been redeemed. |
| `organization_id` | string (uuid4) | yes | The organization ID. |

## DiscountProduct

A product that a discount can be applied to.

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | `MetadataOutputType` | yes |  |
| `id` | string (uuid4) | yes | The ID of the object. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `trial_interval` | anyOf(`TrialInterval`, null) | yes | The interval unit for the trial period. |
| `trial_interval_count` | anyOf(integer, null) | yes | The number of interval units for the trial period. |
| `name` | string | yes | The name of the product. |
| `description` | anyOf(string, null) | yes | The description of the product. |
| `visibility` | `ProductVisibility` | yes | The visibility of the product. |
| `recurring_interval` | anyOf(`RecurringInterval`, null) | yes | The recurring interval of the product. If `None`, the product is a one-time purchase. |
| `recurring_interval_count` | anyOf(integer, null) | yes | Number of interval units of the subscription. If this is set to 1 the charge will happen every interval (e.g. every month), if set to 2 it will be every other month, and so on. None for one-time products. |
| `meter_interval` | anyOf(`RecurringInterval`, null) | yes | The meter cycle of the product, independent of the billing interval. If `None`, metered concerns follow the billing interval. |
| `meter_interval_count` | anyOf(integer, null) | yes | Number of meter interval units. None when no meter cycle is set. |
| `is_recurring` | boolean | yes | Whether the product is a subscription. |
| `is_archived` | boolean | yes | Whether the product is archived and no longer available. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the product. |

## DiscountRedemptionLimitReached

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## DiscountSortProperty

Type: string enum: created_at, -created_at, name, -name, code, -code, redemptions_count, -redemptions_count, ends_at, -ends_at

## DiscountType

Type: string enum: fixed, percentage

## DiscountUpdate

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `name` | anyOf(string, null) |  |  |
| `code` | anyOf(string, null) |  | Code customers can use to apply the discount during checkout. Must be between 3 and 256 characters long and contain only alphanumeric characters.If not provided, the discount can only be applied via the API. |
| `starts_at` | anyOf(string (date-time), null) |  | Optional timestamp after which the discount is redeemable. |
| `ends_at` | anyOf(string (date-time), null) |  | Optional timestamp after which the discount is no longer redeemable. |
| `max_redemptions` | anyOf(integer, null) |  | Optional maximum number of times the discount can be redeemed. |
| `max_redemptions_per_customer` | anyOf(integer, null) |  | Optional maximum number of times the discount can be redeemed by a single customer. |
| `duration` | anyOf(`DiscountDuration`, null) |  |  |
| `duration_in_months` | anyOf(integer, null) |  |  |
| `type` | anyOf(`DiscountType`, null) |  |  |
| `amounts` | anyOf(object, null) |  |  |
| `basis_points` | anyOf(integer, null) |  |  |
| `products` | anyOf(array of string (uuid4), null) |  |  |
| `amount` | anyOf(integer, null) |  |  |
| `currency` | anyOf(`PresentmentCurrency`, null) |  |  |

## Dispute

Schema representing a dispute.

A dispute is a challenge raised by a customer or their bank regarding a payment.

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `status` | `DisputeStatus` | yes | Status of the dispute. `prevented` means we issued a refund before the dispute was escalated, avoiding any fees. |
| `resolved` | boolean | yes | Whether the dispute has been resolved (won or lost). |
| `closed` | boolean | yes | Whether the dispute is closed (prevented, won, or lost). |
| `amount` | integer | yes | Amount in cents disputed. |
| `tax_amount` | integer | yes | Tax amount in cents disputed. |
| `currency` | string | yes | Currency code of the dispute. |
| `reason` | anyOf(string, null) | yes | The reason for the dispute as reported by the card network (e.g. `fraudulent`, `product_not_received`). `None` until the processor reports it. |
| `evidence_due_by` | anyOf(string (date-time), null) | yes | Deadline to submit evidence in response to the dispute. `None` when no response is required. |
| `past_due` | boolean | yes | Whether the evidence submission deadline has passed. |
| `order_id` | string (uuid4) | yes | The ID of the order associated with the dispute. |
| `payment_id` | string (uuid4) | yes | The ID of the payment associated with the dispute. |
| `customer` | `DisputeCustomer` | yes | The customer who was charged for the disputed payment. |
| `case_id` | anyOf(string (uuid4), null) | yes | The ID of the support case for this dispute, if one was opened. |

## DisputeAutoAcceptNotEnabled

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## DisputeCustomer

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the customer. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `metadata` | `MetadataOutputType` | yes |  |
| `external_id` | anyOf(string, null) |  | The ID of the customer in your system. This must be unique within the organization. Once set, it can't be updated. |
| `email` | anyOf(string, null) |  | The email address of the customer. This must be unique within the organization. |
| `email_verified` | boolean | yes | Whether the customer email address is verified. The address is automatically verified when the customer accesses the customer portal using their email address. |
| `type` | `CustomerType` | yes | The type of customer: 'individual' for single users, 'team' for customers with multiple members. |
| `name` | anyOf(string, null) | yes | The name of the customer. |
| `billing_name` | anyOf(string, null) | yes | The name that should appear on the customer's invoices. Falls back to the customer name when not explicitly set. |
| `billing_address` | anyOf(`Address`, null) | yes |  |
| `tax_id` | anyOf(array of , null) | yes |  |
| `locale` | anyOf(string, null) |  |  |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the customer. |
| `default_payment_method_id` | anyOf(string (uuid4), null) |  | The ID of the customer's default payment method, if any. Use the payment methods endpoint to retrieve its details. |
| `deleted_at` | anyOf(string (date-time), null) | yes | Timestamp for when the customer was soft deleted. |
| `first_user_event_at` | anyOf(string (date-time), null) | yes | Timestamp of the first event ingested for this customer. Can predate `created_at`, and is null if no event was ever ingested. |
| `avatar_url` | anyOf(string, null) | yes |  |

## DisputeNotOpenError

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## DisputeSortProperty

Type: string enum: created_at, -created_at, amount, -amount

## DisputeStatus

Type: string enum: prevented, early_warning, needs_response, under_review, lost, won

## DownloadableFileCreate

Schema to create a file to be associated with the downloadables benefit.

| Field | Type | Required | Description |
|---|---|---|---|
| `organization_id` | anyOf(string (uuid4), null) |  |  |
| `name` | string | yes |  |
| `mime_type` | string | yes |  |
| `size` | integer | yes |  |
| `checksum_sha256_base64` | anyOf(string, null) |  |  |
| `upload` | `S3FileCreateMultipart` | yes |  |
| `service` | string | yes |  |
| `version` | anyOf(string, null) |  |  |

## DownloadableFileRead

File to be associated with the downloadables benefit.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `organization_id` | string (uuid4) | yes |  |
| `name` | string | yes |  |
| `path` | string | yes |  |
| `mime_type` | string | yes |  |
| `size` | integer | yes |  |
| `storage_version` | anyOf(string, null) | yes |  |
| `checksum_etag` | anyOf(string, null) | yes |  |
| `checksum_sha256_base64` | anyOf(string, null) | yes |  |
| `checksum_sha256_hex` | anyOf(string, null) | yes |  |
| `last_modified_at` | anyOf(string (date-time), null) | yes |  |
| `version` | anyOf(string, null) | yes |  |
| `service` | string | yes |  |
| `is_uploaded` | boolean | yes |  |
| `created_at` | string (date-time) | yes |  |
| `flagged_malicious_at` | anyOf(string (date-time), null) | yes |  |
| `size_readable` | string | yes |  |

## DownloadableRead

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes |  |
| `benefit_id` | string (uuid4) | yes |  |
| `file` | `FileDownload` | yes |  |

## Event

Type: oneOf(`SystemEvent`, `UserEvent`)

## EventCreateCustomer

| Field | Type | Required | Description |
|---|---|---|---|
| `timestamp` | string (date-time) |  | The timestamp of the event. |
| `name` | string | yes | The name of the event. |
| `organization_id` | anyOf(string (uuid4), null) |  | The ID of the organization owning the event. **Required unless you use an organization token.** |
| `external_id` | anyOf(string, null) |  | Your unique identifier for this event. Useful for deduplication and parent-child relationships. |
| `parent_id` | anyOf(string, null) |  | The ID of the parent event. Can be either a Polar event ID (UUID) or an external event ID. |
| `metadata` | `EventMetadataInput` |  | Key-value object allowing you to store additional information about the event. Some keys like `_llm` are structured data that are handled specially by Polar. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `customer_id` | string (uuid4) | yes | ID of the customer in your Polar organization associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action. Used for member-level attribution in B2B. |

## EventCreateExternalCustomer

| Field | Type | Required | Description |
|---|---|---|---|
| `timestamp` | string (date-time) |  | The timestamp of the event. |
| `name` | string | yes | The name of the event. |
| `organization_id` | anyOf(string (uuid4), null) |  | The ID of the organization owning the event. **Required unless you use an organization token.** |
| `external_id` | anyOf(string, null) |  | Your unique identifier for this event. Useful for deduplication and parent-child relationships. |
| `parent_id` | anyOf(string, null) |  | The ID of the parent event. Can be either a Polar event ID (UUID) or an external event ID. |
| `metadata` | `EventMetadataInput` |  | Key-value object allowing you to store additional information about the event. Some keys like `_llm` are structured data that are handled specially by Polar. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `external_customer_id` | string | yes | ID of the customer in your system associated with the event. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action. Used for member-level attribution in B2B. |

## EventMetadataInput

| Field | Type | Required | Description |
|---|---|---|---|
| `_cost` | `CostMetadata-Input` |  |  |
| `_llm` | `LLMMetadata` |  |  |

## EventMetadataOutput

| Field | Type | Required | Description |
|---|---|---|---|
| `_cost` | `CostMetadata-Output` |  |  |
| `_llm` | `LLMMetadata` |  |  |

## EventName

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string | yes | The name of the event. |
| `label` | string | yes | Human readable label of the event. |
| `source` | `EventSource` | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `occurrences` | integer | yes | Number of times the event has occurred. |
| `first_seen` | string (date-time) | yes | The first time the event occurred. |
| `last_seen` | string (date-time) | yes | The last time the event occurred. |

## EventNamesSortProperty

Type: string enum: name, -name, occurrences, -occurrences, first_seen, -first_seen, last_seen, -last_seen

## EventSortProperty

Type: string enum: timestamp, -timestamp

## EventSource

Type: string enum: system, user

## EventType

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `name` | string | yes | The name of the event type. |
| `label` | string | yes | The label for the event type. |
| `label_property_selector` | anyOf(string, null) |  | Property path to extract dynamic label from event metadata. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event type. |

## EventTypeUpdate

| Field | Type | Required | Description |
|---|---|---|---|
| `label` | string | yes | The label for the event type. |
| `label_property_selector` | anyOf(string, null) |  | Property path to extract a dynamic label from event metadata (e.g., 'subject' or 'metadata.subject'). Set to `null` to clear it. |

## EventTypeWithStats

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | anyOf(string (uuid4), null) |  | The ID of the event type. Null for system event types. |
| `created_at` | anyOf(string (date-time), null) |  | Creation timestamp of the event type. Null for system event types. |
| `modified_at` | anyOf(string (date-time), null) |  | Last modification timestamp of the event type. Null for system event types. |
| `name` | string | yes | The name of the event type. |
| `label` | string | yes | The label for the event type. |
| `label_property_selector` | anyOf(string, null) |  | Property path to extract dynamic label from event metadata. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event type. |
| `source` | `EventSource` | yes | The source of the events (system or user). |
| `occurrences` | integer | yes | Number of times the event has occurred. |
| `first_seen` | string (date-time) | yes | The first time the event occurred. |
| `last_seen` | string (date-time) | yes | The last time the event occurred. |

## EventTypesSortProperty

Type: string enum: name, -name, label, -label, occurrences, -occurrences, first_seen, -first_seen, last_seen, -last_seen

## EventsIngest

| Field | Type | Required | Description |
|---|---|---|---|
| `events` | array of anyOf(`EventCreateCustomer`, `EventCreateExternalCustomer`) | yes | List of events to ingest. |

## EventsIngestResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `inserted` | integer | yes | Number of events inserted. |
| `duplicates` | integer |  | Number of duplicate events skipped. |

## ExistingProductPrice

A price that already exists for this product.

Useful when updating a product if you want to keep an existing price.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes |  |

## ExpiredCheckoutError

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## FileCreate

Type: oneOf(`DownloadableFileCreate`, `ProductMediaFileCreate`, `OrganizationAvatarFileCreate`, `SupportCaseAttachmentFileCreate`)

## FileDownload

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `organization_id` | string (uuid4) | yes |  |
| `name` | string | yes |  |
| `path` | string | yes |  |
| `mime_type` | string | yes |  |
| `size` | integer | yes |  |
| `storage_version` | anyOf(string, null) | yes |  |
| `checksum_etag` | anyOf(string, null) | yes |  |
| `checksum_sha256_base64` | anyOf(string, null) | yes |  |
| `checksum_sha256_hex` | anyOf(string, null) | yes |  |
| `last_modified_at` | anyOf(string (date-time), null) | yes |  |
| `download` | `S3DownloadURL` | yes |  |
| `version` | anyOf(string, null) | yes |  |
| `is_uploaded` | boolean | yes |  |
| `service` | `FileServiceTypes` | yes |  |
| `size_readable` | string | yes |  |

## FilePatch

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | anyOf(string, null) |  |  |
| `version` | anyOf(string, null) |  |  |

## FileRead

Type: oneOf(`DownloadableFileRead`, `ProductMediaFileRead`, `OrganizationAvatarFileRead`, `SupportCaseAttachmentFileRead`)

## FileServiceTypes

Type: string enum: downloadable, product_media, organization_avatar, support_case_attachment

## FileUpload

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `organization_id` | string (uuid4) | yes |  |
| `name` | string | yes |  |
| `path` | string | yes |  |
| `mime_type` | string | yes |  |
| `size` | integer | yes |  |
| `storage_version` | anyOf(string, null) | yes |  |
| `checksum_etag` | anyOf(string, null) | yes |  |
| `checksum_sha256_base64` | anyOf(string, null) | yes |  |
| `checksum_sha256_hex` | anyOf(string, null) | yes |  |
| `last_modified_at` | anyOf(string (date-time), null) | yes |  |
| `upload` | `S3FileUploadMultipart` | yes |  |
| `version` | anyOf(string, null) | yes |  |
| `is_uploaded` | boolean |  |  |
| `service` | `FileServiceTypes` | yes |  |
| `size_readable` | string | yes |  |

## FileUploadCompleted

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes |  |
| `path` | string | yes |  |
| `parts` | array of `S3FileUploadCompletedPart` | yes |  |

## Filter

| Field | Type | Required | Description |
|---|---|---|---|
| `conjunction` | `FilterConjunction` | yes |  |
| `clauses` | array of anyOf(`FilterClause`, `Filter`) | yes |  |

## FilterClause

| Field | Type | Required | Description |
|---|---|---|---|
| `property` | string | yes |  |
| `operator` | `FilterOperator` | yes |  |
| `value` | anyOf(string, integer, boolean) | yes |  |

## FilterConjunction

Type: string enum: and, or

## FilterOperator

Type: string enum: eq, ne, gt, gte, lt, lte, like, not_like

## GenericPayment

Schema of a payment with a generic payment method.

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `processor` | `PaymentProcessor` | yes | The payment processor. |
| `status` | `PaymentStatus` | yes | The payment status. |
| `amount` | integer | yes | The payment amount in cents. |
| `currency` | string | yes | The payment currency |
| `method` | string | yes | The payment method used. |
| `trigger` | anyOf(`PaymentTrigger`, null) | yes | What initiated this payment attempt, e.g. initial purchase, subscription renewal, or an automated dunning retry. |
| `decline_reason` | anyOf(string, null) | yes | Error code, if the payment was declined. |
| `decline_message` | anyOf(string, null) | yes | Human-readable error message, if the payment was declined. |
| `organization_id` | string (uuid4) | yes | The ID of the organization that owns the payment. |
| `checkout_id` | anyOf(string (uuid4), null) | yes | The ID of the checkout session associated with this payment. |
| `order_id` | anyOf(string (uuid4), null) | yes | The ID of the order associated with this payment. |
| `processor_metadata` | object |  | Additional metadata from the payment processor for internal use. |

## GrantedLicenseKey

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `organization_id` | string (uuid4) | yes |  |
| `customer_id` | string (uuid4) | yes |  |
| `customer` | `LicenseKeyCustomer` | yes |  |
| `member_id` | anyOf(string (uuid4), null) | yes | The ID of the seat member holding this key, if any. |
| `member` | anyOf(`LicenseKeyMember`, null) | yes | The seat member holding this key. Set for keys granted through a seat-based product; `null` for keys granted to the customer directly. |
| `benefit_id` | string (uuid4) | yes | The benefit ID. |
| `key` | string | yes |  |
| `display_key` | string | yes |  |
| `status` | string | yes |  |
| `limit_activations` | anyOf(integer, null) | yes |  |
| `usage` | integer | yes |  |
| `limit_usage` | anyOf(integer, null) | yes |  |
| `validations` | integer | yes |  |
| `last_validated_at` | anyOf(string (date-time), null) | yes |  |
| `expires_at` | anyOf(string (date-time), null) | yes |  |

## HTTPValidationError

| Field | Type | Required | Description |
|---|---|---|---|
| `detail` | array of `ValidationError` |  |  |

## InactiveSubscription

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## IntrospectTokenRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `token` | string | yes |  |
| `token_type_hint` | anyOf(string enum: access_token, refresh_token, null) |  |  |
| `client_id` | string | yes |  |
| `client_secret` | string | yes |  |

## IntrospectTokenResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `active` | boolean | yes |  |
| `client_id` | string | yes |  |
| `token_type` | string enum: access_token, refresh_token | yes |  |
| `scope` | string | yes |  |
| `sub_type` | `SubType` | yes |  |
| `sub` | string | yes |  |
| `organizations` | array of string | yes |  |
| `aud` | string | yes |  |
| `iss` | string | yes |  |
| `exp` | integer | yes |  |
| `iat` | integer | yes |  |

## KrCardPayment

Schema of a payment with a South Korean card payment method.

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `processor` | `PaymentProcessor` | yes | The payment processor. |
| `status` | `PaymentStatus` | yes | The payment status. |
| `amount` | integer | yes | The payment amount in cents. |
| `currency` | string | yes | The payment currency |
| `method` | string | yes | The payment method used. |
| `trigger` | anyOf(`PaymentTrigger`, null) | yes | What initiated this payment attempt, e.g. initial purchase, subscription renewal, or an automated dunning retry. |
| `decline_reason` | anyOf(string, null) | yes | Error code, if the payment was declined. |
| `decline_message` | anyOf(string, null) | yes | Human-readable error message, if the payment was declined. |
| `organization_id` | string (uuid4) | yes | The ID of the organization that owns the payment. |
| `checkout_id` | anyOf(string (uuid4), null) | yes | The ID of the checkout session associated with this payment. |
| `order_id` | anyOf(string (uuid4), null) | yes | The ID of the order associated with this payment. |
| `processor_metadata` | object |  | Additional metadata from the payment processor for internal use. |
| `method_metadata` | `KrCardPaymentMetadata` | yes | Additional metadata for the South Korean card payment method. |

## KrCardPaymentMetadata

Additional metadata for a South Korean card payment method.

| Field | Type | Required | Description |
|---|---|---|---|
| `brand` | anyOf(string, null) | yes | The local South Korean card brand used for the payment. |
| `last4` | anyOf(string, null) | yes | The last 4 digits of the card number. |

## LLMMetadata

| Field | Type | Required | Description |
|---|---|---|---|
| `vendor` | string | yes | The vendor of the event. |
| `model` | string | yes | The model used for the event. |
| `prompt` | anyOf(string, null) |  | The LLM prompt used for the event. |
| `response` | anyOf(string, null) |  | The LLM response used for the event. |
| `input_tokens` | integer | yes | The number of LLM input tokens used for the event. |
| `cached_input_tokens` | integer |  | The number of LLM cached tokens that were used for the event. |
| `output_tokens` | integer | yes | The number of LLM output tokens used for the event. |
| `total_tokens` | integer | yes | The total number of LLM tokens used for the event. |

## LegacyOrganizationStatus

Legacy organization status values kept for backward compatibility in schemas
using OrganizationPublicBase.

Type: string enum: created, under_review, denied, active

## LegacyRecurringProductPrice

Type: oneOf(`LegacyRecurringProductPriceFixed`, `LegacyRecurringProductPriceCustom`)

## LegacyRecurringProductPriceCustom

A pay-what-you-want recurring price for a product, i.e. a subscription.

**Deprecated**: The recurring interval should be set on the product itself.

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the price. |
| `source` | `ProductPriceSource` | yes | The source of the price . `catalog` is a predefined price, while `ad_hoc` is a price created dynamically on a Checkout session. |
| `amount_type` | string | yes |  |
| `price_currency` | string | yes | The currency in which the customer will be charged. |
| `tax_behavior` | anyOf(`TaxBehaviorOption`, null) | yes | The tax behavior of the price. If null, it defaults to the organization's default tax behavior. |
| `is_archived` | boolean | yes | Whether the price is archived and no longer available. |
| `product_id` | string (uuid4) | yes | The ID of the product owning the price. |
| `type` | string | yes | The type of the price. |
| `recurring_interval` | `RecurringInterval` | yes | The recurring interval of the price. |
| `minimum_amount` | integer | yes | The minimum amount the customer can pay. If 0, the price is 'free or pay what you want'. |
| `maximum_amount` | anyOf(integer, null) | yes | The maximum amount the customer can pay. |
| `preset_amount` | anyOf(integer, null) | yes | The initial amount shown to the customer. |
| `legacy` | boolean | yes |  |

## LegacyRecurringProductPriceFixed

A recurring price for a product, i.e. a subscription.

**Deprecated**: The recurring interval should be set on the product itself.

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the price. |
| `source` | `ProductPriceSource` | yes | The source of the price . `catalog` is a predefined price, while `ad_hoc` is a price created dynamically on a Checkout session. |
| `amount_type` | string | yes |  |
| `price_currency` | string | yes | The currency in which the customer will be charged. |
| `tax_behavior` | anyOf(`TaxBehaviorOption`, null) | yes | The tax behavior of the price. If null, it defaults to the organization's default tax behavior. |
| `is_archived` | boolean | yes | Whether the price is archived and no longer available. |
| `product_id` | string (uuid4) | yes | The ID of the product owning the price. |
| `type` | string | yes | The type of the price. |
| `recurring_interval` | `RecurringInterval` | yes | The recurring interval of the price. |
| `price_amount` | integer | yes | The price in cents. |
| `legacy` | boolean | yes |  |

## LicenseKeyActivate

| Field | Type | Required | Description |
|---|---|---|---|
| `key` | string | yes |  |
| `organization_id` | string (uuid4) | yes |  |
| `label` | string | yes |  |
| `conditions` | object |  | Key-value object allowing you to set conditions that must match when validating the license key. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `meta` | object |  | Key-value object allowing you to store additional information about the activation The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |

## LicenseKeyActivationBase

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes |  |
| `license_key_id` | string (uuid4) | yes |  |
| `label` | string | yes |  |
| `meta` | object | yes |  |
| `created_at` | string (date-time) | yes |  |
| `modified_at` | anyOf(string (date-time), null) | yes |  |

## LicenseKeyActivationCreated

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes |  |
| `license_key_id` | string (uuid4) | yes |  |
| `label` | string | yes |  |
| `meta` | object | yes |  |
| `created_at` | string (date-time) | yes |  |
| `modified_at` | anyOf(string (date-time), null) | yes |  |
| `license_key` | `GrantedLicenseKey` | yes |  |

## LicenseKeyActivationRead

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes |  |
| `license_key_id` | string (uuid4) | yes |  |
| `label` | string | yes |  |
| `meta` | object | yes |  |
| `created_at` | string (date-time) | yes |  |
| `modified_at` | anyOf(string (date-time), null) | yes |  |
| `license_key` | `LicenseKeyRead` | yes |  |

## LicenseKeyCustomer

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the customer. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `metadata` | `MetadataOutputType` | yes |  |
| `external_id` | anyOf(string, null) |  | The ID of the customer in your system. This must be unique within the organization. Once set, it can't be updated. |
| `email` | anyOf(string, null) |  | The email address of the customer. This must be unique within the organization. |
| `email_verified` | boolean | yes | Whether the customer email address is verified. The address is automatically verified when the customer accesses the customer portal using their email address. |
| `type` | `CustomerType` | yes | The type of customer: 'individual' for single users, 'team' for customers with multiple members. |
| `name` | anyOf(string, null) | yes | The name of the customer. |
| `billing_name` | anyOf(string, null) | yes | The name that should appear on the customer's invoices. Falls back to the customer name when not explicitly set. |
| `billing_address` | anyOf(`Address`, null) | yes |  |
| `tax_id` | anyOf(array of , null) | yes |  |
| `locale` | anyOf(string, null) |  |  |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the customer. |
| `default_payment_method_id` | anyOf(string (uuid4), null) |  | The ID of the customer's default payment method, if any. Use the payment methods endpoint to retrieve its details. |
| `deleted_at` | anyOf(string (date-time), null) | yes | Timestamp for when the customer was soft deleted. |
| `first_user_event_at` | anyOf(string (date-time), null) | yes | Timestamp of the first event ingested for this customer. Can predate `created_at`, and is null if no event was ever ingested. |
| `avatar_url` | anyOf(string, null) | yes |  |

## LicenseKeyDeactivate

| Field | Type | Required | Description |
|---|---|---|---|
| `key` | string | yes |  |
| `organization_id` | string (uuid4) | yes |  |
| `activation_id` | string (uuid4) | yes |  |

## LicenseKeyMember

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `email` | string | yes | The email address of the seat member. |
| `external_id` | anyOf(string, null) | yes | The external ID of the seat member, if set. |

## LicenseKeyRead

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `organization_id` | string (uuid4) | yes |  |
| `customer_id` | string (uuid4) | yes |  |
| `customer` | `LicenseKeyCustomer` | yes |  |
| `member_id` | anyOf(string (uuid4), null) | yes | The ID of the seat member holding this key, if any. |
| `member` | anyOf(`LicenseKeyMember`, null) | yes | The seat member holding this key. Set for keys granted through a seat-based product; `null` for keys granted to the customer directly. |
| `benefit_id` | string (uuid4) | yes | The benefit ID. |
| `key` | string | yes |  |
| `display_key` | string | yes |  |
| `status` | `LicenseKeyStatus` | yes |  |
| `limit_activations` | anyOf(integer, null) | yes |  |
| `usage` | integer | yes |  |
| `limit_usage` | anyOf(integer, null) | yes |  |
| `validations` | integer | yes |  |
| `last_validated_at` | anyOf(string (date-time), null) | yes |  |
| `expires_at` | anyOf(string (date-time), null) | yes |  |

## LicenseKeyStatus

Type: string enum: granted, revoked, disabled

## LicenseKeyUpdate

| Field | Type | Required | Description |
|---|---|---|---|
| `status` | anyOf(`LicenseKeyStatus`, null) |  |  |
| `usage` | integer |  |  |
| `limit_activations` | anyOf(integer, null) |  |  |
| `limit_usage` | anyOf(integer, null) |  |  |
| `expires_at` | anyOf(string (date-time), null) |  |  |

## LicenseKeyUser

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes |  |
| `email` | anyOf(string, null) |  |  |
| `public_name` | string | yes |  |
| `avatar_url` | anyOf(string, null) |  |  |

## LicenseKeyValidate

| Field | Type | Required | Description |
|---|---|---|---|
| `key` | string | yes |  |
| `organization_id` | string (uuid4) | yes |  |
| `activation_id` | anyOf(string (uuid4), null) |  |  |
| `benefit_id` | anyOf(string (uuid4), null) |  |  |
| `customer_id` | anyOf(string (uuid4), null) |  |  |
| `increment_usage` | anyOf(integer, null) |  |  |
| `conditions` | object |  | Key-value object allowing you to set conditions that must match when validating the license key. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |

## LicenseKeyWithActivations

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `organization_id` | string (uuid4) | yes |  |
| `customer_id` | string (uuid4) | yes |  |
| `customer` | `LicenseKeyCustomer` | yes |  |
| `member_id` | anyOf(string (uuid4), null) | yes | The ID of the seat member holding this key, if any. |
| `member` | anyOf(`LicenseKeyMember`, null) | yes | The seat member holding this key. Set for keys granted through a seat-based product; `null` for keys granted to the customer directly. |
| `benefit_id` | string (uuid4) | yes | The benefit ID. |
| `key` | string | yes |  |
| `display_key` | string | yes |  |
| `status` | `LicenseKeyStatus` | yes |  |
| `limit_activations` | anyOf(integer, null) | yes |  |
| `usage` | integer | yes |  |
| `limit_usage` | anyOf(integer, null) | yes |  |
| `validations` | integer | yes |  |
| `last_validated_at` | anyOf(string (date-time), null) | yes |  |
| `expires_at` | anyOf(string (date-time), null) | yes |  |
| `activations` | array of `LicenseKeyActivationBase` | yes |  |

## ListResourceWithCursorPagination_Event_

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `Event` | yes |  |
| `pagination` | `CursorPagination` | yes |  |

## ListResource_BenefitDownloadableFile_

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `BenefitDownloadableFile` | yes |  |
| `pagination` | `Pagination` | yes |  |

## ListResource_BenefitGrant_

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `BenefitGrant` | yes |  |
| `pagination` | `Pagination` | yes |  |

## ListResource_Benefit_

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `Benefit` | yes |  |
| `pagination` | `Pagination` | yes |  |

## ListResource_CheckoutLink_

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `CheckoutLink` | yes |  |
| `pagination` | `Pagination` | yes |  |

## ListResource_Checkout_

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `Checkout` | yes |  |
| `pagination` | `Pagination` | yes |  |

## ListResource_CustomField_

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `CustomField` | yes |  |
| `pagination` | `Pagination` | yes |  |

## ListResource_CustomerBenefitGrant_

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `CustomerBenefitGrant` | yes |  |
| `pagination` | `Pagination` | yes |  |

## ListResource_CustomerCustomerMeter_

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `CustomerCustomerMeter` | yes |  |
| `pagination` | `Pagination` | yes |  |

## ListResource_CustomerMeter_

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `CustomerMeter` | yes |  |
| `pagination` | `Pagination` | yes |  |

## ListResource_CustomerOrder_

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `CustomerOrder` | yes |  |
| `pagination` | `Pagination` | yes |  |

## ListResource_CustomerPaymentMethod_

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `CustomerPaymentMethod` | yes |  |
| `pagination` | `Pagination` | yes |  |

## ListResource_CustomerPortalMember_

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `CustomerPortalMember` | yes |  |
| `pagination` | `Pagination` | yes |  |

## ListResource_CustomerSubscription_

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `CustomerSubscription` | yes |  |
| `pagination` | `Pagination` | yes |  |

## ListResource_Customer_

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `Customer` | yes |  |
| `pagination` | `Pagination` | yes |  |

## ListResource_Discount_

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `Discount` | yes |  |
| `pagination` | `Pagination` | yes |  |

## ListResource_Dispute_

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `Dispute` | yes |  |
| `pagination` | `Pagination` | yes |  |

## ListResource_DownloadableRead_

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `DownloadableRead` | yes |  |
| `pagination` | `Pagination` | yes |  |

## ListResource_EventName_

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `EventName` | yes |  |
| `pagination` | `Pagination` | yes |  |

## ListResource_EventTypeWithStats_

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `EventTypeWithStats` | yes |  |
| `pagination` | `Pagination` | yes |  |

## ListResource_Event_

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `Event` | yes |  |
| `pagination` | `Pagination` | yes |  |

## ListResource_FileRead_

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `FileRead` | yes |  |
| `pagination` | `Pagination` | yes |  |

## ListResource_LicenseKeyRead_

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `LicenseKeyRead` | yes |  |
| `pagination` | `Pagination` | yes |  |

## ListResource_Member_

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `Member` | yes |  |
| `pagination` | `Pagination` | yes |  |

## ListResource_Meter_

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `Meter` | yes |  |
| `pagination` | `Pagination` | yes |  |

## ListResource_Order_

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `Order` | yes |  |
| `pagination` | `Pagination` | yes |  |

## ListResource_Organization_

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `Organization` | yes |  |
| `pagination` | `Pagination` | yes |  |

## ListResource_PaymentMethod_

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `PaymentMethod` | yes |  |
| `pagination` | `Pagination` | yes |  |

## ListResource_Payment_

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `Payment` | yes |  |
| `pagination` | `Pagination` | yes |  |

## ListResource_Product_

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `Product` | yes |  |
| `pagination` | `Pagination` | yes |  |

## ListResource_Refund_

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `Refund` | yes |  |
| `pagination` | `Pagination` | yes |  |

## ListResource_Subscription_

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `Subscription` | yes |  |
| `pagination` | `Pagination` | yes |  |

## ListResource_WebhookDelivery_

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `WebhookDelivery` | yes |  |
| `pagination` | `Pagination` | yes |  |

## ListResource_WebhookEndpoint_

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `WebhookEndpoint` | yes |  |
| `pagination` | `Pagination` | yes |  |

## Member

A member of a customer.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the member. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `customer_id` | string (uuid4) | yes | The ID of the customer this member belongs to. |
| `email` | string | yes | The email address of the member. |
| `name` | anyOf(string, null) | yes | The name of the member. |
| `external_id` | anyOf(string, null) | yes | The ID of the member in your system. This must be unique within the customer. |
| `role` | `MemberRole` | yes | The role of the member within the customer. |

## MemberCreateFromCustomer

Schema for creating a new member nested under a customer.

The customer is taken from the URL path, so it's not part of the body.

| Field | Type | Required | Description |
|---|---|---|---|
| `email` | string (email) | yes | The email address of the member. |
| `name` | anyOf(string, null) |  |  |
| `external_id` | anyOf(string, null) |  | The ID of the member in your system. This must be unique within the customer. |
| `role` | string enum: member, billing_manager |  | The role of the member within the customer. To assign or transfer ownership, use the member update endpoint. |

## MemberOwnerCreate

Schema for creating an owner member during customer creation.

| Field | Type | Required | Description |
|---|---|---|---|
| `email` | string (email) | yes | The email address of the member. |
| `name` | anyOf(string, null) |  |  |
| `external_id` | anyOf(string, null) |  | The ID of the member in your system. This must be unique within the customer. |

## MemberRole

Type: string enum: owner, billing_manager, member

## MemberSortProperty

Type: string enum: created_at, -created_at

## MemberUpdate

Schema for updating a member.

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | anyOf(string, null) |  |  |
| `email` | anyOf(string (email), null) |  |  |
| `role` | anyOf(`MemberRole`, null) |  | The role of the member within the customer. |

## MetadataOutputType

Type: object

## MetadataQuery

Type: anyOf(object, null)

## Meter

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | `MetadataOutputType` | yes |  |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `name` | string | yes | The name of the meter. Will be shown on customer's invoices and usage. |
| `unit` | `MeterUnit` | yes | The unit of the meter. |
| `custom_label` | anyOf(string, null) |  | The label for the custom unit. |
| `custom_multiplier` | anyOf(integer, null) |  | The multiplier to convert from base unit to display scale. |
| `filter` | `Filter` | yes | The filter to apply on events that'll be used to calculate the meter. |
| `aggregation` | oneOf(`CountAggregation`, `PropertyAggregation`, `UniqueAggregation`) | yes | The aggregation to apply on the filtered events to calculate the meter. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the meter. |
| `archived_at` | anyOf(string (date-time), null) |  | Whether the meter is archived and the time it was archived. |

## MeterCreate

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `name` | string | yes | The name of the meter. Will be shown on customer's invoices and usage. |
| `unit` | `MeterUnit` |  | The unit of the meter. |
| `custom_label` | anyOf(string, null) |  | The label for the custom unit, e.g. 'request'. Required when unit is 'custom'. |
| `custom_multiplier` | anyOf(integer, null) |  | The multiplier to convert from the base unit to display scale, e.g. 1000 to display per 1000 units. Defaults to 1 when not provided. |
| `filter` | `Filter` | yes | The filter to apply on events that'll be used to calculate the meter. |
| `aggregation` | oneOf(`CountAggregation`, `PropertyAggregation`, `UniqueAggregation`) | yes | The aggregation to apply on the filtered events to calculate the meter. |
| `organization_id` | anyOf(string (uuid4), null) |  | The ID of the organization owning the meter. **Required unless you use an organization token.** |

## MeterCreditEvent

An event created by Polar when credits are added to a customer meter.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `MeterCreditedMetadata` | yes |  |

## MeterCreditedMetadata

| Field | Type | Required | Description |
|---|---|---|---|
| `meter_id` | string | yes |  |
| `units` | integer | yes |  |
| `rollover` | boolean | yes |  |

## MeterQuantities

| Field | Type | Required | Description |
|---|---|---|---|
| `quantities` | array of `MeterQuantity` | yes |  |
| `total` | number | yes | The total quantity for the period. |

## MeterQuantity

| Field | Type | Required | Description |
|---|---|---|---|
| `timestamp` | string (date-time) | yes | The timestamp for the current period. |
| `quantity` | number | yes | The quantity for the current period. |

## MeterResetEvent

An event created by Polar when a customer meter is reset.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `MeterResetMetadata` | yes |  |

## MeterResetMetadata

| Field | Type | Required | Description |
|---|---|---|---|
| `meter_id` | string | yes |  |

## MeterSortProperty

Type: string enum: created_at, -created_at, name, -name

## MeterUnit

Type: string enum: scalar, token, custom

## MeterUpdate

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `name` | anyOf(string, null) |  | The name of the meter. Will be shown on customer's invoices and usage. |
| `unit` | anyOf(`MeterUnit`, null) |  | The unit of the meter. |
| `custom_label` | anyOf(string, null) |  | The label for the custom unit. Required when unit is 'custom'. |
| `custom_multiplier` | anyOf(integer, null) |  | The multiplier to convert from base unit to display scale. Required when unit is 'custom'. |
| `filter` | anyOf(`Filter`, null) |  | The filter to apply on events that'll be used to calculate the meter. |
| `aggregation` | anyOf(oneOf(`CountAggregation`, `PropertyAggregation`, `UniqueAggregation`), null) |  | The aggregation to apply on the filtered events to calculate the meter. |
| `is_archived` | anyOf(boolean, null) |  | Whether the meter is archived. Archived meters are no longer used for billing. |

## Metric

Information about a metric.

| Field | Type | Required | Description |
|---|---|---|---|
| `slug` | string | yes | Unique identifier for the metric. |
| `display_name` | string | yes | Human-readable name for the metric. |
| `type` | `MetricType` | yes | Type of the metric, useful to know the unit or format of the value. |

## MetricPeriod

| Field | Type | Required | Description |
|---|---|---|---|
| `timestamp` | string (date-time) | yes | Timestamp of this period data. |
| `active_subscriptions` | anyOf(integer, number, null) |  |  |
| `committed_subscriptions` | anyOf(integer, number, null) |  |  |
| `monthly_recurring_revenue` | anyOf(integer, number, null) |  |  |
| `trial_monthly_recurring_revenue` | anyOf(integer, number, null) |  |  |
| `committed_monthly_recurring_revenue` | anyOf(integer, number, null) |  |  |
| `trial_committed_monthly_recurring_revenue` | anyOf(integer, number, null) |  |  |
| `average_revenue_per_user` | anyOf(integer, number, null) |  |  |
| `checkouts` | anyOf(integer, number, null) |  |  |
| `succeeded_checkouts` | anyOf(integer, number, null) |  |  |
| `churned_subscriptions` | anyOf(integer, number, null) |  |  |
| `churn_rate` | anyOf(integer, number, null) |  |  |
| `seats_total` | anyOf(integer, number, null) |  |  |
| `seats_claimed` | anyOf(integer, number, null) |  |  |
| `seats_pending` | anyOf(integer, number, null) |  |  |
| `seat_customers` | anyOf(integer, number, null) |  |  |
| `new_seat_customers` | anyOf(integer, number, null) |  |  |
| `churned_seat_customers` | anyOf(integer, number, null) |  |  |
| `orders` | anyOf(integer, number, null) |  |  |
| `revenue` | anyOf(integer, number, null) |  |  |
| `net_revenue` | anyOf(integer, number, null) |  |  |
| `cumulative_revenue` | anyOf(integer, number, null) |  |  |
| `net_cumulative_revenue` | anyOf(integer, number, null) |  |  |
| `costs` | anyOf(integer, number, null) |  |  |
| `cumulative_costs` | anyOf(integer, number, null) |  |  |
| `average_order_value` | anyOf(integer, number, null) |  |  |
| `net_average_order_value` | anyOf(integer, number, null) |  |  |
| `cost_per_user` | anyOf(integer, number, null) |  |  |
| `active_user_by_event` | anyOf(integer, number, null) |  |  |
| `one_time_products` | anyOf(integer, number, null) |  |  |
| `one_time_products_revenue` | anyOf(integer, number, null) |  |  |
| `one_time_products_net_revenue` | anyOf(integer, number, null) |  |  |
| `new_subscriptions` | anyOf(integer, number, null) |  |  |
| `new_subscriptions_revenue` | anyOf(integer, number, null) |  |  |
| `new_subscriptions_net_revenue` | anyOf(integer, number, null) |  |  |
| `renewed_subscriptions` | anyOf(integer, number, null) |  |  |
| `renewed_subscriptions_revenue` | anyOf(integer, number, null) |  |  |
| `renewed_subscriptions_net_revenue` | anyOf(integer, number, null) |  |  |
| `canceled_subscriptions` | anyOf(integer, number, null) |  |  |
| `canceled_subscriptions_customer_service` | anyOf(integer, number, null) |  |  |
| `canceled_subscriptions_low_quality` | anyOf(integer, number, null) |  |  |
| `canceled_subscriptions_missing_features` | anyOf(integer, number, null) |  |  |
| `canceled_subscriptions_switched_service` | anyOf(integer, number, null) |  |  |
| `canceled_subscriptions_too_complex` | anyOf(integer, number, null) |  |  |
| `canceled_subscriptions_too_expensive` | anyOf(integer, number, null) |  |  |
| `canceled_subscriptions_unused` | anyOf(integer, number, null) |  |  |
| `canceled_subscriptions_other` | anyOf(integer, number, null) |  |  |
| `annual_recurring_revenue` | anyOf(integer, number, null) |  |  |
| `committed_annual_recurring_revenue` | anyOf(integer, number, null) |  |  |
| `checkouts_conversion` | anyOf(integer, number, null) |  |  |
| `ltv` | anyOf(integer, number, null) |  |  |
| `gross_margin` | anyOf(integer, number, null) |  |  |
| `gross_margin_percentage` | anyOf(integer, number, null) |  |  |
| `cashflow` | anyOf(integer, number, null) |  |  |
| `average_seats_per_customer` | anyOf(integer, number, null) |  |  |
| `seat_utilization_rate` | anyOf(integer, number, null) |  |  |

## MetricType

Type: string enum: scalar, currency, currency_sub_cent, percentage

## Metrics

| Field | Type | Required | Description |
|---|---|---|---|
| `active_subscriptions` | anyOf(`Metric`, null) |  |  |
| `committed_subscriptions` | anyOf(`Metric`, null) |  |  |
| `monthly_recurring_revenue` | anyOf(`Metric`, null) |  |  |
| `trial_monthly_recurring_revenue` | anyOf(`Metric`, null) |  |  |
| `committed_monthly_recurring_revenue` | anyOf(`Metric`, null) |  |  |
| `trial_committed_monthly_recurring_revenue` | anyOf(`Metric`, null) |  |  |
| `average_revenue_per_user` | anyOf(`Metric`, null) |  |  |
| `checkouts` | anyOf(`Metric`, null) |  |  |
| `succeeded_checkouts` | anyOf(`Metric`, null) |  |  |
| `churned_subscriptions` | anyOf(`Metric`, null) |  |  |
| `churn_rate` | anyOf(`Metric`, null) |  |  |
| `seats_total` | anyOf(`Metric`, null) |  |  |
| `seats_claimed` | anyOf(`Metric`, null) |  |  |
| `seats_pending` | anyOf(`Metric`, null) |  |  |
| `seat_customers` | anyOf(`Metric`, null) |  |  |
| `new_seat_customers` | anyOf(`Metric`, null) |  |  |
| `churned_seat_customers` | anyOf(`Metric`, null) |  |  |
| `orders` | anyOf(`Metric`, null) |  |  |
| `revenue` | anyOf(`Metric`, null) |  |  |
| `net_revenue` | anyOf(`Metric`, null) |  |  |
| `cumulative_revenue` | anyOf(`Metric`, null) |  |  |
| `net_cumulative_revenue` | anyOf(`Metric`, null) |  |  |
| `costs` | anyOf(`Metric`, null) |  |  |
| `cumulative_costs` | anyOf(`Metric`, null) |  |  |
| `average_order_value` | anyOf(`Metric`, null) |  |  |
| `net_average_order_value` | anyOf(`Metric`, null) |  |  |
| `cost_per_user` | anyOf(`Metric`, null) |  |  |
| `active_user_by_event` | anyOf(`Metric`, null) |  |  |
| `one_time_products` | anyOf(`Metric`, null) |  |  |
| `one_time_products_revenue` | anyOf(`Metric`, null) |  |  |
| `one_time_products_net_revenue` | anyOf(`Metric`, null) |  |  |
| `new_subscriptions` | anyOf(`Metric`, null) |  |  |
| `new_subscriptions_revenue` | anyOf(`Metric`, null) |  |  |
| `new_subscriptions_net_revenue` | anyOf(`Metric`, null) |  |  |
| `renewed_subscriptions` | anyOf(`Metric`, null) |  |  |
| `renewed_subscriptions_revenue` | anyOf(`Metric`, null) |  |  |
| `renewed_subscriptions_net_revenue` | anyOf(`Metric`, null) |  |  |
| `canceled_subscriptions` | anyOf(`Metric`, null) |  |  |
| `canceled_subscriptions_customer_service` | anyOf(`Metric`, null) |  |  |
| `canceled_subscriptions_low_quality` | anyOf(`Metric`, null) |  |  |
| `canceled_subscriptions_missing_features` | anyOf(`Metric`, null) |  |  |
| `canceled_subscriptions_switched_service` | anyOf(`Metric`, null) |  |  |
| `canceled_subscriptions_too_complex` | anyOf(`Metric`, null) |  |  |
| `canceled_subscriptions_too_expensive` | anyOf(`Metric`, null) |  |  |
| `canceled_subscriptions_unused` | anyOf(`Metric`, null) |  |  |
| `canceled_subscriptions_other` | anyOf(`Metric`, null) |  |  |
| `annual_recurring_revenue` | anyOf(`Metric`, null) |  |  |
| `committed_annual_recurring_revenue` | anyOf(`Metric`, null) |  |  |
| `checkouts_conversion` | anyOf(`Metric`, null) |  |  |
| `ltv` | anyOf(`Metric`, null) |  |  |
| `gross_margin` | anyOf(`Metric`, null) |  |  |
| `gross_margin_percentage` | anyOf(`Metric`, null) |  |  |
| `cashflow` | anyOf(`Metric`, null) |  |  |
| `average_seats_per_customer` | anyOf(`Metric`, null) |  |  |
| `seat_utilization_rate` | anyOf(`Metric`, null) |  |  |

## MetricsIntervalLimit

Date interval limit to get metrics for a given interval.

| Field | Type | Required | Description |
|---|---|---|---|
| `min_days` | integer | yes | Minimum number of days for this interval. |
| `max_days` | integer | yes | Maximum number of days for this interval. |

## MetricsIntervalsLimits

Date interval limits to get metrics for each interval.

| Field | Type | Required | Description |
|---|---|---|---|
| `hour` | `MetricsIntervalLimit` | yes | Limits for the hour interval. |
| `day` | `MetricsIntervalLimit` | yes | Limits for the day interval. |
| `week` | `MetricsIntervalLimit` | yes | Limits for the week interval. |
| `month` | `MetricsIntervalLimit` | yes | Limits for the month interval. |
| `year` | `MetricsIntervalLimit` | yes | Limits for the year interval. |

## MetricsLimits

Date limits to get metrics.

| Field | Type | Required | Description |
|---|---|---|---|
| `min_date` | string (date) | yes | Minimum date to get metrics. |
| `intervals` | `MetricsIntervalsLimits` | yes | Limits for each interval. |

## MetricsResponse

Metrics response schema.

| Field | Type | Required | Description |
|---|---|---|---|
| `periods` | array of `MetricPeriod` | yes | List of data for each timestamp. |
| `totals` | `MetricsTotals` | yes | Totals for the whole selected period. |
| `metrics` | `Metrics` | yes | Information about the returned metrics. |

## MetricsTotals

| Field | Type | Required | Description |
|---|---|---|---|
| `active_subscriptions` | anyOf(integer, number, null) |  |  |
| `committed_subscriptions` | anyOf(integer, number, null) |  |  |
| `monthly_recurring_revenue` | anyOf(integer, number, null) |  |  |
| `trial_monthly_recurring_revenue` | anyOf(integer, number, null) |  |  |
| `committed_monthly_recurring_revenue` | anyOf(integer, number, null) |  |  |
| `trial_committed_monthly_recurring_revenue` | anyOf(integer, number, null) |  |  |
| `average_revenue_per_user` | anyOf(integer, number, null) |  |  |
| `checkouts` | anyOf(integer, number, null) |  |  |
| `succeeded_checkouts` | anyOf(integer, number, null) |  |  |
| `churned_subscriptions` | anyOf(integer, number, null) |  |  |
| `churn_rate` | anyOf(integer, number, null) |  |  |
| `seats_total` | anyOf(integer, number, null) |  |  |
| `seats_claimed` | anyOf(integer, number, null) |  |  |
| `seats_pending` | anyOf(integer, number, null) |  |  |
| `seat_customers` | anyOf(integer, number, null) |  |  |
| `new_seat_customers` | anyOf(integer, number, null) |  |  |
| `churned_seat_customers` | anyOf(integer, number, null) |  |  |
| `orders` | anyOf(integer, number, null) |  |  |
| `revenue` | anyOf(integer, number, null) |  |  |
| `net_revenue` | anyOf(integer, number, null) |  |  |
| `cumulative_revenue` | anyOf(integer, number, null) |  |  |
| `net_cumulative_revenue` | anyOf(integer, number, null) |  |  |
| `costs` | anyOf(integer, number, null) |  |  |
| `cumulative_costs` | anyOf(integer, number, null) |  |  |
| `average_order_value` | anyOf(integer, number, null) |  |  |
| `net_average_order_value` | anyOf(integer, number, null) |  |  |
| `cost_per_user` | anyOf(integer, number, null) |  |  |
| `active_user_by_event` | anyOf(integer, number, null) |  |  |
| `one_time_products` | anyOf(integer, number, null) |  |  |
| `one_time_products_revenue` | anyOf(integer, number, null) |  |  |
| `one_time_products_net_revenue` | anyOf(integer, number, null) |  |  |
| `new_subscriptions` | anyOf(integer, number, null) |  |  |
| `new_subscriptions_revenue` | anyOf(integer, number, null) |  |  |
| `new_subscriptions_net_revenue` | anyOf(integer, number, null) |  |  |
| `renewed_subscriptions` | anyOf(integer, number, null) |  |  |
| `renewed_subscriptions_revenue` | anyOf(integer, number, null) |  |  |
| `renewed_subscriptions_net_revenue` | anyOf(integer, number, null) |  |  |
| `canceled_subscriptions` | anyOf(integer, number, null) |  |  |
| `canceled_subscriptions_customer_service` | anyOf(integer, number, null) |  |  |
| `canceled_subscriptions_low_quality` | anyOf(integer, number, null) |  |  |
| `canceled_subscriptions_missing_features` | anyOf(integer, number, null) |  |  |
| `canceled_subscriptions_switched_service` | anyOf(integer, number, null) |  |  |
| `canceled_subscriptions_too_complex` | anyOf(integer, number, null) |  |  |
| `canceled_subscriptions_too_expensive` | anyOf(integer, number, null) |  |  |
| `canceled_subscriptions_unused` | anyOf(integer, number, null) |  |  |
| `canceled_subscriptions_other` | anyOf(integer, number, null) |  |  |
| `annual_recurring_revenue` | anyOf(integer, number, null) |  |  |
| `committed_annual_recurring_revenue` | anyOf(integer, number, null) |  |  |
| `checkouts_conversion` | anyOf(integer, number, null) |  |  |
| `ltv` | anyOf(integer, number, null) |  |  |
| `gross_margin` | anyOf(integer, number, null) |  |  |
| `gross_margin_percentage` | anyOf(integer, number, null) |  |  |
| `cashflow` | anyOf(integer, number, null) |  |  |
| `average_seats_per_customer` | anyOf(integer, number, null) |  |  |
| `seat_utilization_rate` | anyOf(integer, number, null) |  |  |

## MissingInvoiceBillingDetails

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## NotOpenCheckout

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## NotPermitted

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## OAuth2ClientConfiguration

| Field | Type | Required | Description |
|---|---|---|---|
| `redirect_uris` | array of string (uri) | yes |  |
| `token_endpoint_auth_method` | string enum: client_secret_basic, client_secret_post, none |  |  |
| `grant_types` | array of string enum: authorization_code, refresh_token |  |  |
| `response_types` | array of string |  |  |
| `id_token_signed_response_alg` | string enum: RS256, ES256 |  | Signing algorithm for ID tokens. Defaults to RS256. |
| `scope` | string |  |  |
| `client_name` | string | yes |  |
| `client_uri` | anyOf(string, null) |  |  |
| `logo_uri` | anyOf(string (uri), null) |  |  |
| `tos_uri` | anyOf(string (uri), null) |  |  |
| `policy_uri` | anyOf(string (uri), null) |  |  |
| `default_sub_type` | `SubType` |  |  |

## OAuth2ClientConfigurationUpdate

| Field | Type | Required | Description |
|---|---|---|---|
| `redirect_uris` | array of string (uri) | yes |  |
| `token_endpoint_auth_method` | string enum: client_secret_basic, client_secret_post, none |  |  |
| `grant_types` | array of string enum: authorization_code, refresh_token |  |  |
| `response_types` | array of string |  |  |
| `id_token_signed_response_alg` | string enum: RS256, ES256 |  | Signing algorithm for ID tokens. Defaults to RS256. |
| `scope` | string |  |  |
| `client_name` | string | yes |  |
| `client_uri` | anyOf(string, null) |  |  |
| `logo_uri` | anyOf(string (uri), null) |  |  |
| `tos_uri` | anyOf(string (uri), null) |  |  |
| `policy_uri` | anyOf(string (uri), null) |  |  |
| `default_sub_type` | `SubType` |  |  |
| `client_id` | string | yes |  |

## OAuth2ClientPublic

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `client_id` | string | yes |  |
| `client_name` | anyOf(string, null) | yes |  |
| `client_uri` | anyOf(string, null) | yes |  |
| `logo_uri` | anyOf(string, null) | yes |  |
| `tos_uri` | anyOf(string, null) | yes |  |
| `policy_uri` | anyOf(string, null) | yes |  |

## OffSessionChargesNotEnabled

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## Order

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `status` | `OrderStatus` | yes |  |
| `paid` | boolean | yes | Whether the order has been paid for. |
| `subtotal_amount` | integer | yes | Amount in cents, before discounts and taxes. |
| `discount_amount` | integer | yes | Discount amount in cents. |
| `net_amount` | integer | yes | Amount in cents, after discounts but before taxes. |
| `tax_amount` | integer | yes | Sales tax amount in cents. |
| `total_amount` | integer | yes | Amount in cents, after discounts and taxes. |
| `applied_balance_amount` | integer | yes | Customer's balance amount applied to this invoice. Can increase the total amount paid, if the customer has a negative balance, or decrease it, if the customer has a positive balance.Amount in cents. |
| `due_amount` | integer | yes | Amount in cents that is due for this order. |
| `refunded_amount` | integer | yes | Amount refunded in cents. |
| `refunded_tax_amount` | integer | yes | Sales tax refunded in cents. |
| `currency` | string | yes |  |
| `billing_reason` | `OrderBillingReason` | yes |  |
| `billing_name` | anyOf(string, null) | yes | The name of the customer that should appear on the invoice. |
| `billing_address` | anyOf(`Address`, null) | yes |  |
| `invoice_number` | anyOf(string, null) | yes | The invoice number associated with this order. `null` while the order is in `draft` status; assigned at finalize. |
| `is_invoice_generated` | boolean | yes | Whether an invoice has been generated for this order. |
| `receipt_number` | anyOf(string, null) | yes | The receipt number for this order. Set once the order is paid for organizations with receipts enabled. When set, a downloadable receipt PDF can be obtained via the receipt endpoint. |
| `seats` | anyOf(integer, null) |  | Number of seats purchased (for seat-based one-time orders). |
| `units` | anyOf(integer, null) | yes | Number of units purchased (for unit-based pricing). |
| `customer_id` | string (uuid4) | yes |  |
| `product_id` | anyOf(string (uuid4), null) | yes |  |
| `discount_id` | anyOf(string (uuid4), null) | yes |  |
| `subscription_id` | anyOf(string (uuid4), null) | yes |  |
| `checkout_id` | anyOf(string (uuid4), null) | yes |  |
| `next_payment_attempt_at` | anyOf(string (date-time), null) |  | When the next automatic payment retry is scheduled. `null` if the order is not in dunning or all retries have been exhausted. |
| `metadata` | `MetadataOutputType` | yes |  |
| `custom_field_data` | object |  | Key-value object storing custom field values. |
| `platform_fee_amount` | integer | yes | Platform fee amount in cents. |
| `platform_fee_currency` | anyOf(string, null) | yes | Currency of the platform fee. |
| `customer` | `OrderCustomer` | yes |  |
| `product` | anyOf(`OrderProduct`, null) | yes |  |
| `discount` | anyOf(oneOf(`DiscountFixedOnceForeverDurationBase`, `DiscountFixedRepeatDurationBase`, `DiscountPercentageOnceForeverDurationBase`, `DiscountPercentageRepeatDurationBase`), null) | yes |  |
| `subscription` | anyOf(`OrderSubscription`, null) | yes |  |
| `items` | array of `OrderItemSchema` | yes | Line items composing the order. |
| `description` | string | yes | A summary description of the order. |
| `refundable_amount` | integer | yes | Amount in cents that can still be refunded (net, before taxes). Accounts for any applied customer balance and previous refunds. |
| `refundable_tax_amount` | integer | yes | Sales tax in cents that would be refunded if the full refundable amount is refunded. |

## OrderBillingReason

Type: string enum: purchase, subscription_create, subscription_cycle, subscription_update, subscription_meter_cycle

## OrderBillingReasonInternal

Internal billing reasons with additional granularity.

Type: string enum: purchase, subscription_create, subscription_cycle, subscription_cycle_after_trial, subscription_cancel, subscription_update, subscription_meter_cycle

## OrderCreate

Schema to create a draft order for an off-session charge.

| Field | Type | Required | Description |
|---|---|---|---|
| `custom_field_data` | object |  | Key-value object storing custom field values. |
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `organization_id` | anyOf(string (uuid4), null) |  | The ID of the organization the order belongs to. **Required unless you use an organization token.** The customer and product must belong to this organization. |
| `currency` | anyOf(string, null) |  | The currency to charge in (ISO 4217, lowercase, e.g. `usd`). Defaults to the organization's default currency; specify it to force a different one, or when the product isn't priced in the organization's default currency. |
| `amount` | anyOf(integer, null) |  | A custom amount to charge, in the smallest currency unit. Overrides the product's price; defaults to the product's configured price (0 for free products). A positive amount must be at least the currency's minimum. Can't be combined with `units`. |
| `units` | anyOf(integer, null) |  | The number of units to charge for. Required when the product has unit-based pricing, and rejected otherwise. The amount comes from the price's tiers. Can't be combined with `amount`. |
| `description` | anyOf(string, null) |  | A custom description for the order's line item, shown on the invoice and receipt (e.g. `5,000 tokens`). Defaults to the product name. |
| `customer_id` | string (uuid4) | yes | The ID of the customer the order is for. Must belong to the order's organization. |
| `product_id` | string (uuid4) | yes | The ID of the one-time product to charge for. Must belong to the order's organization. Only fixed-price, free and unit-based products are supported. |

## OrderCustomer

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the customer. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `metadata` | `MetadataOutputType` | yes |  |
| `external_id` | anyOf(string, null) |  | The ID of the customer in your system. This must be unique within the organization. Once set, it can't be updated. |
| `email` | anyOf(string, null) |  | The email address of the customer. This must be unique within the organization. |
| `email_verified` | boolean | yes | Whether the customer email address is verified. The address is automatically verified when the customer accesses the customer portal using their email address. |
| `type` | `CustomerType` | yes | The type of customer: 'individual' for single users, 'team' for customers with multiple members. |
| `name` | anyOf(string, null) | yes | The name of the customer. |
| `billing_name` | anyOf(string, null) | yes | The name that should appear on the customer's invoices. Falls back to the customer name when not explicitly set. |
| `billing_address` | anyOf(`Address`, null) | yes |  |
| `tax_id` | anyOf(array of , null) | yes |  |
| `locale` | anyOf(string, null) |  |  |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the customer. |
| `default_payment_method_id` | anyOf(string (uuid4), null) |  | The ID of the customer's default payment method, if any. Use the payment methods endpoint to retrieve its details. |
| `deleted_at` | anyOf(string (date-time), null) | yes | Timestamp for when the customer was soft deleted. |
| `first_user_event_at` | anyOf(string (date-time), null) | yes | Timestamp of the first event ingested for this customer. Can predate `created_at`, and is null if no event was ever ingested. |
| `avatar_url` | anyOf(string, null) | yes |  |

## OrderExportColumn

Type: string enum: email, created_at, product, net_amount, currency, status, invoice_number, customer_name, billing_name, billing_country, subtotal_amount, discount_amount

## OrderFinalize

Schema to finalize a draft order and trigger an off-session charge.

| Field | Type | Required | Description |
|---|---|---|---|
| `payment_method_id` | anyOf(string (uuid4), null) |  | ID of the payment method to charge. Must belong to the order's customer. Falls back to the customer's default payment method when unset. |

## OrderInvoice

Order's invoice data.

| Field | Type | Required | Description |
|---|---|---|---|
| `url` | string | yes | The URL to the invoice. |

## OrderItemSchema

An order line item.

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `label` | string | yes | Description of the line item charge. |
| `amount` | integer | yes | Amount in cents, before discounts and taxes. |
| `tax_amount` | integer | yes | Sales tax amount in cents. |
| `proration` | boolean | yes | Whether this charge is due to a proration. |
| `product_price_id` | anyOf(string (uuid4), null) | yes | Associated price ID, if any. |
| `start_timestamp` | anyOf(string (date-time), null) | yes | Start of the period covered by this line item, if any. |
| `end_timestamp` | anyOf(string (date-time), null) | yes | End of the period covered by this line item, if any. |

## OrderNotDraft

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## OrderNotEligibleForInvoice

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## OrderPaidEvent

An event created by Polar when an order is paid.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `OrderPaidMetadata` | yes |  |

## OrderPaidMetadata

| Field | Type | Required | Description |
|---|---|---|---|
| `order_id` | string | yes |  |
| `product_id` | string |  |  |
| `billing_type` | string |  |  |
| `amount` | integer | yes |  |
| `currency` | string |  |  |
| `net_amount` | integer |  |  |
| `tax_amount` | integer |  |  |
| `applied_balance_amount` | integer |  |  |
| `discount_amount` | integer |  |  |
| `discount_id` | string |  |  |
| `platform_fee` | integer |  |  |
| `subscription_id` | string |  |  |
| `recurring_interval` | string |  |  |
| `recurring_interval_count` | integer |  |  |

## OrderProduct

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | `MetadataOutputType` | yes |  |
| `id` | string (uuid4) | yes | The ID of the object. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `trial_interval` | anyOf(`TrialInterval`, null) | yes | The interval unit for the trial period. |
| `trial_interval_count` | anyOf(integer, null) | yes | The number of interval units for the trial period. |
| `name` | string | yes | The name of the product. |
| `description` | anyOf(string, null) | yes | The description of the product. |
| `visibility` | `ProductVisibility` | yes | The visibility of the product. |
| `recurring_interval` | anyOf(`RecurringInterval`, null) | yes | The recurring interval of the product. If `None`, the product is a one-time purchase. |
| `recurring_interval_count` | anyOf(integer, null) | yes | Number of interval units of the subscription. If this is set to 1 the charge will happen every interval (e.g. every month), if set to 2 it will be every other month, and so on. None for one-time products. |
| `meter_interval` | anyOf(`RecurringInterval`, null) | yes | The meter cycle of the product, independent of the billing interval. If `None`, metered concerns follow the billing interval. |
| `meter_interval_count` | anyOf(integer, null) | yes | Number of meter interval units. None when no meter cycle is set. |
| `is_recurring` | boolean | yes | Whether the product is a subscription. |
| `is_archived` | boolean | yes | Whether the product is archived and no longer available. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the product. |

## OrderReceipt

Order's receipt data.

| Field | Type | Required | Description |
|---|---|---|---|
| `url` | string | yes | The URL to the receipt PDF. |

## OrderRefundedEvent

An event created by Polar when an order is refunded.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `OrderRefundedMetadata` | yes |  |

## OrderRefundedMetadata

| Field | Type | Required | Description |
|---|---|---|---|
| `order_id` | string | yes |  |
| `refunded_amount` | integer | yes |  |
| `currency` | string | yes |  |

## OrderSortProperty

Type: string enum: created_at, -created_at, status, -status, invoice_number, -invoice_number, amount, -amount, net_amount, -net_amount, customer, -customer

## OrderStatus

Type: string enum: draft, pending, paid, refunded, partially_refunded, void

## OrderSubscription

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | `MetadataOutputType` | yes |  |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `amount` | integer | yes | The amount of the subscription. |
| `currency` | string | yes | The currency of the subscription. |
| `recurring_interval` | `RecurringInterval` | yes | The interval at which the subscription recurs. |
| `recurring_interval_count` | integer | yes | Number of interval units of the subscription. If this is set to 1 the charge will happen every interval (e.g. every month), if set to 2 it will be every other month, and so on. |
| `status` | `SubscriptionStatus` | yes | The status of the subscription. |
| `current_period_start` | string (date-time) | yes | The start timestamp of the current billing period. |
| `current_period_end` | string (date-time) | yes | The end timestamp of the current billing period. |
| `current_meter_period_start` | anyOf(string (date-time), null) | yes | The start timestamp of the current meter period, if the product has a meter cycle set. Metered credits are granted and overage is settled on this cadence. |
| `current_meter_period_end` | anyOf(string (date-time), null) | yes | The end timestamp of the current meter period, if the product has a meter cycle set. This is when credits next renew. |
| `trial_start` | anyOf(string (date-time), null) | yes | The start timestamp of the trial period, if any. |
| `trial_end` | anyOf(string (date-time), null) | yes | The end timestamp of the trial period, if any. |
| `cancel_at_period_end` | boolean | yes | Whether the subscription will be canceled at the end of the current period. |
| `canceled_at` | anyOf(string (date-time), null) | yes | The timestamp when the subscription was canceled. The subscription might still be active if `cancel_at_period_end` is `true`. |
| `started_at` | anyOf(string (date-time), null) | yes | The timestamp when the subscription started. |
| `ends_at` | anyOf(string (date-time), null) | yes | The timestamp when the subscription will end. |
| `ended_at` | anyOf(string (date-time), null) | yes | The timestamp when the subscription ended. |
| `past_due_at` | anyOf(string (date-time), null) |  | The timestamp when the subscription entered `past_due` status. |
| `pause_at_period_end` | boolean | yes | Whether the subscription will be paused at the end of the current period. |
| `paused_at` | anyOf(string (date-time), null) | yes | The timestamp when the subscription was paused. |
| `resumes_at` | anyOf(string (date-time), null) | yes | The timestamp when a paused subscription is scheduled to automatically resume, if set. |
| `customer_id` | string (uuid4) | yes | The ID of the subscribed customer. |
| `product_id` | string (uuid4) | yes | The ID of the subscribed product. |
| `discount_id` | anyOf(string (uuid4), null) | yes | The ID of the applied discount, if any. |
| `checkout_id` | anyOf(string (uuid4), null) | yes |  |
| `seats` | anyOf(integer, null) |  | The number of seats for seat-based subscriptions. None for non-seat subscriptions. |
| `units` | anyOf(integer, null) | yes | The number of units for unit-based subscriptions. None for non-unit subscriptions. |
| `customer_cancellation_reason` | anyOf(`CustomerCancellationReason`, null) | yes |  |
| `customer_cancellation_comment` | anyOf(string, null) | yes |  |

## OrderUnvoidedEvent

An event created by Polar when an order is unvoided.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `OrderUnvoidedMetadata` | yes |  |

## OrderUnvoidedMetadata

| Field | Type | Required | Description |
|---|---|---|---|
| `order_id` | string | yes |  |
| `amount` | integer | yes |  |
| `currency` | string | yes |  |

## OrderUpdate

Schema to update an order.

| Field | Type | Required | Description |
|---|---|---|---|
| `billing_name` | anyOf(string, null) |  | The name of the customer that should appear on the invoice. |
| `billing_address` | anyOf(`AddressInput`, null) |  | The address of the customer that should appear on the invoice. Address fields used for tax calculation can only be updated on draft orders. |

## OrderUser

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes |  |
| `email` | anyOf(string, null) |  |  |
| `public_name` | string | yes |  |
| `avatar_url` | anyOf(string, null) |  |  |
| `github_username` | anyOf(string, null) |  |  |

## OrderVoidedEvent

An event created by Polar when an order is voided.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `OrderVoidedMetadata` | yes |  |

## OrderVoidedMetadata

| Field | Type | Required | Description |
|---|---|---|---|
| `order_id` | string | yes |  |
| `amount` | integer | yes |  |
| `currency` | string | yes |  |

## Organization

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `name` | string | yes | Organization name shown in checkout, customer portal, emails etc. |
| `slug` | string | yes | Unique organization slug in checkout, customer portal and credit card statements. |
| `avatar_url` | anyOf(string, null) | yes | Avatar URL shown in checkout, customer portal, emails etc. |
| `proration_behavior` | `SubscriptionProrationBehavior` | yes | Proration behavior applied when customer updates their subscription from the portal. |
| `allow_customer_updates` | boolean | yes | Whether customers can update their subscriptions from the customer portal. |
| `email` | anyOf(string, null) | yes | Public support email. |
| `website` | anyOf(string, null) | yes | Official website of the organization. |
| `socials` | array of `OrganizationSocialLink` | yes | Links to social profiles. |
| `status` | `OrganizationStatus` | yes | Current organization status |
| `details_submitted_at` | anyOf(string (date-time), null) | yes | When the business details were submitted for review. |
| `onboarding_resubmission_requested_at` | anyOf(string (date-time), null) | yes | When Polar requested that the organization review and resubmit its onboarding information, if applicable. |
| `sso_enforced` | boolean | yes | Whether members must access this organization through its SSO connection. |
| `default_presentment_currency` | string | yes | Default presentment currency. Used as fallback in checkout and customer portal, if the customer's local currency is not available. |
| `default_tax_behavior` | `TaxBehaviorOption` | yes | Default tax behavior applied on products. |
| `feature_settings` | anyOf(`OrganizationFeatureSettings`, null) | yes | Organization feature settings |
| `subscription_settings` | `OrganizationSubscriptionSettings` | yes | Settings related to subscriptions management |
| `customer_email_settings` | `OrganizationCustomerEmailSettings` | yes | Settings related to customer emails |
| `customer_portal_settings` | `OrganizationCustomerPortalSettings` | yes | Settings related to the customer portal |
| `dispute_settings` | `OrganizationDisputeSettings` | yes | Settings related to disputes |
| `embed_hosts` | array of string | yes | Hosts allowed to embed this organization's checkout. An entry is a host and an optional port, without a scheme: HTTPS is always allowed, and HTTP too for local hosts — `localhost`, any `.localhost` or `.local` name, and loopback or private addresses. `*.example.com` matches any subdomain, but not `example.com` itself. An app origin such as `chrome-extension://abcdef` carries its scheme, having no host to match on. |
| `country` | anyOf(string enum: AD, AE, AF, AG, AI, AL, AM, AO, AQ, AR, AS, AT, null) |  | Two-letter country code (ISO 3166-1 alpha-2). |
| `account_id` | anyOf(string (uuid4), null) | yes | ID of the transactions account. |
| `payout_account_id` | anyOf(string (uuid4), null) | yes | ID of the payout account. |
| `capabilities` | `OrganizationCapabilities` | yes | Capabilities currently granted to the organization. |

## OrganizationAvatarFileCreate

Schema to create a file to be used as an organization avatar.

| Field | Type | Required | Description |
|---|---|---|---|
| `organization_id` | anyOf(string (uuid4), null) |  |  |
| `name` | string | yes |  |
| `mime_type` | string | yes | MIME type of the file. Only images are supported for this type of file. |
| `size` | integer | yes | Size of the file. A maximum of 1 MB is allowed for this type of file. |
| `checksum_sha256_base64` | anyOf(string, null) |  |  |
| `upload` | `S3FileCreateMultipart` | yes |  |
| `service` | string | yes |  |
| `version` | anyOf(string, null) |  |  |

## OrganizationAvatarFileRead

File to be used as an organization avatar.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `organization_id` | string (uuid4) | yes |  |
| `name` | string | yes |  |
| `path` | string | yes |  |
| `mime_type` | string | yes |  |
| `size` | integer | yes |  |
| `storage_version` | anyOf(string, null) | yes |  |
| `checksum_etag` | anyOf(string, null) | yes |  |
| `checksum_sha256_base64` | anyOf(string, null) | yes |  |
| `checksum_sha256_hex` | anyOf(string, null) | yes |  |
| `last_modified_at` | anyOf(string (date-time), null) | yes |  |
| `version` | anyOf(string, null) | yes |  |
| `service` | string | yes |  |
| `is_uploaded` | boolean | yes |  |
| `created_at` | string (date-time) | yes |  |
| `size_readable` | string | yes |  |
| `public_url` | string | yes |  |

## OrganizationCapabilities

| Field | Type | Required | Description |
|---|---|---|---|
| `checkout_payments` | boolean | yes | Whether the organization can accept new checkout payments. |
| `subscription_renewals` | boolean | yes | Whether the organization can process subscription renewals. |
| `payouts` | boolean | yes | Whether the organization can withdraw its balance. |
| `refunds` | boolean | yes | Whether the organization can issue refunds. |
| `api_access` | boolean | yes | Whether the organization can access the API. |
| `dashboard_access` | boolean | yes | Whether the organization can access the dashboard. |

## OrganizationCompanyLegalEntitySchema

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `registered_name` | string | yes |  |

## OrganizationCreate

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string | yes |  |
| `slug` | string | yes |  |
| `avatar_url` | anyOf(string (uri), null) |  |  |
| `legal_entity` | anyOf(oneOf(`OrganizationIndividualLegalEntitySchema`, `OrganizationCompanyLegalEntitySchema`), null) |  |  |
| `email` | anyOf(string (email), null) |  | Public support email. |
| `website` | anyOf(string (uri), null) |  | Official website of the organization. |
| `socials` | anyOf(array of `OrganizationSocialLink`, null) |  | Link to social profiles. |
| `details` | anyOf(`OrganizationDetails`, null) |  | Additional, private, business details Polar needs about active organizations for compliance (KYC). |
| `country` | anyOf(string enum: AD, AE, AF, AG, AI, AL, AM, AO, AQ, AR, AS, AT, null) |  | Two-letter country code (ISO 3166-1 alpha-2). |
| `feature_settings` | anyOf(`OrganizationFeatureSettingsUpdate`, null) |  |  |
| `subscription_settings` | anyOf(`OrganizationSubscriptionSettings`, null) |  |  |
| `customer_email_settings` | anyOf(`OrganizationCustomerEmailSettings`, null) |  |  |
| `customer_portal_settings` | anyOf(`OrganizationCustomerPortalSettings`, null) |  |  |
| `default_presentment_currency` | `PresentmentCurrency` |  | Default presentment currency for the organization |
| `default_tax_behavior` | `TaxBehaviorOption` |  | Default tax behavior applied on products. |

## OrganizationCustomerEmailSettings

| Field | Type | Required | Description |
|---|---|---|---|
| `order_confirmation` | boolean | yes |  |
| `payment_method_expiration_reminder` | boolean | yes |  |
| `subscription_cancellation` | boolean | yes |  |
| `subscription_confirmation` | boolean | yes |  |
| `subscription_cycled` | boolean | yes |  |
| `subscription_cycled_after_trial` | boolean | yes |  |
| `subscription_past_due` | boolean | yes |  |
| `subscription_paused` | boolean | yes |  |
| `subscription_resumed` | boolean | yes |  |
| `subscription_renewal_reminder` | boolean | yes |  |
| `subscription_revoked` | boolean | yes |  |
| `subscription_trial_conversion_reminder` | boolean | yes |  |
| `subscription_uncanceled` | boolean | yes |  |
| `subscription_updated` | boolean | yes |  |

## OrganizationCustomerPortalSettings

| Field | Type | Required | Description |
|---|---|---|---|
| `usage` | `CustomerPortalUsageSettings` | yes |  |
| `subscription` | `CustomerPortalSubscriptionSettings` | yes |  |
| `customer` | `CustomerPortalCustomerSettings` |  |  |

## OrganizationDetails

| Field | Type | Required | Description |
|---|---|---|---|
| `product_description` | anyOf(string, null) |  | Description of digital products being sold. |
| `selling_categories` | array of string |  | Categories of products being sold. |
| `pricing_models` | array of string |  | Pricing models used by the organization. |
| `switching` | boolean |  | Switching from another platform? |
| `switching_from` | anyOf(string enum: paddle, lemon_squeezy, gumroad, stripe, other, null) |  | Which platform the organization is migrating from. |
| `about` | anyOf(string, null) |  | Brief information about you and your business. |
| `intended_use` | anyOf(string, null) |  | How the organization will integrate and use Polar. |
| `customer_acquisition` | array of string |  | Main customer acquisition channels. |
| `future_annual_revenue` | anyOf(integer, null) |  | Estimated revenue in the next 12 months |
| `previous_annual_revenue` | anyOf(integer, null) |  | Revenue from last year if applicable. |

## OrganizationDisputeSettings

`auto_accept_below_amount` is in Polar's settlement currency (USD).

| Field | Type | Required | Description |
|---|---|---|---|
| `auto_accept_below_amount` | anyOf(integer, null) | yes |  |

## OrganizationDisputeSettingsUpdate

| Field | Type | Required | Description |
|---|---|---|---|
| `auto_accept_below_amount` | anyOf(integer, null) |  | Concede disputes below this amount, in USD cents, without asking the organization. A dispute charged in another currency converts at the rate its payment settled at. `null` turns it off. The disputed amount and the processor's dispute fee are still deducted. |

## OrganizationFeatureSettings

| Field | Type | Required | Description |
|---|---|---|---|
| `issue_funding_enabled` | boolean |  | If this organization has issue funding enabled |
| `wallets_enabled` | boolean |  | If this organization has Wallets enabled |
| `member_model_enabled` | boolean |  | If this organization has the Member model enabled |
| `checkout_localization_enabled` | boolean |  | If this organization has checkout localization enabled |
| `overview_metrics` | anyOf(array of string, null) |  | Ordered list of metric slugs shown on the dashboard overview. |
| `reset_proration_behavior_enabled` | boolean |  | If this organization has access to reset proration behavior. |
| `off_session_charges_enabled` | boolean |  | If this organization can create and finalize draft orders via the API (off-session charges against a saved payment method). |
| `meter_cycling_enabled` | boolean |  | If this organization can set a separate meter cycle on recurring products (a meter interval independent of the billing interval). |
| `slack_benefit_enabled` | boolean |  | Enables the slack shared channel benefit |
| `preview_access_enabled` | boolean |  | If this organization has preview access to new features enabled |
| `disputes_enabled` | boolean |  | If this organization has the disputes dashboard enabled |
| `sso_enabled` | boolean |  | If this organization has single sign-on configuration enabled |
| `dispute_auto_accept_enabled` | boolean |  | If this organization can set a threshold below which Polar concedes disputes on its behalf. Requires `disputes_enabled`. |
| `compass_enabled` | boolean |  | If this organization has the split product navigation (Billing / Compass / Customers) enabled in the dashboard |
| `merchant_migration_enabled` | boolean |  | If this organization can migrate its billing from another provider (e.g. Stripe) to Polar. |

## OrganizationFeatureSettingsUpdate

Feature settings that organizations can update themselves.

Other feature settings are managed by Polar staff: they're ignored if
provided and keep their current value.

| Field | Type | Required | Description |
|---|---|---|---|
| `member_model_enabled` | boolean |  | If this organization has the Member model enabled |
| `checkout_localization_enabled` | boolean |  | If this organization has checkout localization enabled |
| `overview_metrics` | anyOf(array of string, null) |  | Ordered list of metric slugs shown on the dashboard overview. |

## OrganizationIndividualLegalEntitySchema

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |

## OrganizationNotReadyForPayments

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## OrganizationNotificationSettings

| Field | Type | Required | Description |
|---|---|---|---|
| `new_order` | boolean | yes |  |
| `new_subscription` | boolean | yes |  |
| `chargeback_prevention` | boolean | yes |  |
| `subscription_renewal` | boolean | yes |  |

## OrganizationSocialLink

| Field | Type | Required | Description |
|---|---|---|---|
| `platform` | `OrganizationSocialPlatforms` | yes | The social platform of the URL |
| `url` | string (uri) | yes | The URL to the organization profile |

## OrganizationSocialPlatforms

Type: string enum: x, github, facebook, instagram, youtube, tiktok, linkedin, threads, discord, other

## OrganizationSortProperty

Type: string enum: created_at, -created_at, slug, -slug, name, -name, next_review_threshold, -next_review_threshold, days_in_status, -days_in_status

## OrganizationStatus

Type: string enum: created, review, snoozed, denied, active, blocked, offboarding, offboarded

## OrganizationSubscriptionSettings

| Field | Type | Required | Description |
|---|---|---|---|
| `allow_multiple_subscriptions` | boolean | yes |  |
| `proration_behavior` | string enum: invoice, prorate, next_period | yes |  |
| `benefit_revocation_grace_period` | integer | yes |  |
| `prevent_trial_abuse` | boolean | yes |  |
| `allow_customer_updates` | boolean | yes |  |

## OrganizationUpdate

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | anyOf(string, null) |  |  |
| `avatar_url` | anyOf(string (uri), null) |  |  |
| `email` | anyOf(string (email), null) |  | Public support email. |
| `website` | anyOf(string (uri), null) |  | Official website of the organization. |
| `socials` | anyOf(array of `OrganizationSocialLink`, null) |  | Links to social profiles. |
| `details` | anyOf(`OrganizationDetails`, null) |  | Additional, private, business details Polar needs about active organizations for compliance (KYC). |
| `country` | anyOf(string enum: AD, AE, AF, AG, AI, AL, AM, AO, AQ, AR, AS, AT, null) |  | Two-letter country code (ISO 3166-1 alpha-2). |
| `feature_settings` | anyOf(`OrganizationFeatureSettingsUpdate`, null) |  |  |
| `subscription_settings` | anyOf(`OrganizationSubscriptionSettings`, null) |  |  |
| `customer_email_settings` | anyOf(`OrganizationCustomerEmailSettings`, null) |  |  |
| `customer_portal_settings` | anyOf(`OrganizationCustomerPortalSettings`, null) |  |  |
| `dispute_settings` | anyOf(`OrganizationDisputeSettingsUpdate`, null) |  |  |
| `default_presentment_currency` | anyOf(`PresentmentCurrency`, null) |  | Default presentment currency for the organization |
| `default_tax_behavior` | anyOf(`TaxBehaviorOption`, null) |  | Default tax behavior applied on products. |
| `sso_enforced` | anyOf(boolean, null) |  | Whether members must access this organization through its SSO connection. Turning this on requires an active SSO session for this organization and at least one enabled SSO connection. |
| `embed_hosts` | anyOf(array of string, null) |  |  |

## Pagination

| Field | Type | Required | Description |
|---|---|---|---|
| `total_count` | integer | yes |  |
| `max_page` | integer | yes |  |

## PauseResumeNotAllowed

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## Payment

Type: anyOf(`CardPayment`, `KrCardPayment`, `GenericPayment`)

## PaymentActionRequired

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## PaymentError

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## PaymentFailed

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## PaymentMethod

Type: anyOf(`CustomerPaymentMethodCard`, `CustomerPaymentMethodKrCard`, `CustomerPaymentMethodGeneric`)

## PaymentMethodCard

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `processor` | `PaymentProcessor` | yes |  |
| `customer_id` | string (uuid4) | yes |  |
| `type` | string | yes |  |
| `method_metadata` | `PaymentMethodCardMetadata` | yes |  |

## PaymentMethodCardMetadata

| Field | Type | Required | Description |
|---|---|---|---|
| `brand` | string | yes |  |
| `last4` | string | yes |  |
| `exp_month` | integer | yes |  |
| `exp_year` | integer | yes |  |
| `wallet` | anyOf(string, null) |  |  |

## PaymentMethodGeneric

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `processor` | `PaymentProcessor` | yes |  |
| `customer_id` | string (uuid4) | yes |  |
| `type` | string | yes |  |

## PaymentMethodInUseByActiveSubscription

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## PaymentMethodKrCard

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `processor` | `PaymentProcessor` | yes |  |
| `customer_id` | string (uuid4) | yes |  |
| `type` | string | yes |  |
| `method_metadata` | `PaymentMethodKrCardMetadata` | yes |  |

## PaymentMethodKrCardMetadata

| Field | Type | Required | Description |
|---|---|---|---|
| `brand` | anyOf(string, null) | yes |  |
| `last4` | anyOf(string, null) | yes |  |

## PaymentMethodRequired

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## PaymentMethodSetupFailed

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## PaymentNotReady

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## PaymentProcessor

Type: string enum: stripe

## PaymentSortProperty

Type: string enum: created_at, -created_at, status, -status, amount, -amount, method, -method

## PaymentStatus

Type: string enum: pending, succeeded, failed

## PaymentTrigger

Type: string enum: purchase, subscription_cycle, retry_dunning, retry_customer, retry_payment_method_update, retry_admin, retry_payment_alert

## PendingSubscriptionUpdate

Pending update to be applied to a subscription at the beginning of the next period.

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `applies_at` | string (date-time) | yes | The date and time when the subscription update will be applied. |
| `product_id` | anyOf(string (uuid4), null) | yes | ID of the new product to apply to the subscription. If `null`, the product won't be changed. |
| `seats` | anyOf(integer, null) | yes | Number of seats to apply to the subscription. If `null`, the number of seats won't be changed. |
| `units` | anyOf(integer, null) | yes | Number of units to apply to the subscription. If `null`, the number of units won't be changed. |

## PortalAuthenticatedUser

Information about the authenticated portal user.

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes | Type of authenticated user: 'customer' or 'member' |
| `name` | anyOf(string, null) | yes | User's name, if available. |
| `email` | string | yes | User's email address. |
| `customer_id` | string (uuid4) | yes | Associated customer ID. |
| `member_id` | anyOf(string (uuid4), null) |  | Member ID. Only set for members. |
| `role` | anyOf(string, null) |  | Member role (owner, billing_manager, member). Only set for members. |

## PresentmentCurrency

Type: string enum: aed, all, amd, aoa, ars, aud, awg, azn, bam, bbd, bdt, bif

## Product

A product.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `trial_interval` | anyOf(`TrialInterval`, null) | yes | The interval unit for the trial period. |
| `trial_interval_count` | anyOf(integer, null) | yes | The number of interval units for the trial period. |
| `name` | string | yes | The name of the product. |
| `description` | anyOf(string, null) | yes | The description of the product. |
| `visibility` | `ProductVisibility` | yes | The visibility of the product. |
| `recurring_interval` | anyOf(`RecurringInterval`, null) | yes | The recurring interval of the product. If `None`, the product is a one-time purchase. |
| `recurring_interval_count` | anyOf(integer, null) | yes | Number of interval units of the subscription. If this is set to 1 the charge will happen every interval (e.g. every month), if set to 2 it will be every other month, and so on. None for one-time products. |
| `meter_interval` | anyOf(`RecurringInterval`, null) | yes | The meter cycle of the product, independent of the billing interval. If `None`, metered concerns follow the billing interval. |
| `meter_interval_count` | anyOf(integer, null) | yes | Number of meter interval units. None when no meter cycle is set. |
| `is_recurring` | boolean | yes | Whether the product is a subscription. |
| `is_archived` | boolean | yes | Whether the product is archived and no longer available. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the product. |
| `metadata` | `MetadataOutputType` | yes |  |
| `is_deletable` | boolean | yes | Whether the product can be permanently deleted. Products referenced by an order, subscription, trial or discount cannot be deleted. |
| `prices` | array of oneOf(`LegacyRecurringProductPrice`, `ProductPrice`) | yes | List of prices for this product. |
| `benefits` | array of `Benefit` | yes | List of benefits granted by the product. |
| `medias` | array of `ProductMediaFileRead` | yes | List of medias associated to the product. |
| `attached_custom_fields` | array of `AttachedCustomField` | yes | List of custom fields attached to the product. |

## ProductBenefitsUpdate

Schema to update the benefits granted by a product.

| Field | Type | Required | Description |
|---|---|---|---|
| `benefits` | array of string (uuid4) | yes | List of benefit IDs. Each one must be on the same organization as the product. |

## ProductBillingType

Type: string enum: one_time, recurring

## ProductCreate

Type: oneOf(`ProductCreateRecurring`, `ProductCreateOneTime`)

## ProductCreateOneTime

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `name` | string | yes | The name of the product. |
| `description` | anyOf(string, null) |  | The description of the product. |
| `visibility` | `ProductVisibility` |  | The visibility of the product. |
| `prices` | array of oneOf(`ProductPriceFixedCreate`, `ProductPriceCustomCreate`, `ProductPriceSeatBasedCreate`, `ProductPriceUnitBasedCreate`, `ProductPriceMeteredUnitCreate`, `ProductPriceMeteredTiersCreate`) | yes | List of available prices for this product. It may combine at most one fixed price with one seat-based price (billed as `fixed + seat_charge`), or contain a single custom or free price, plus any number of metered prices. A free price cannot be combined with other prices, and a custom price cannot be combined with a fixed or seat-based price. Metered prices are not supported on one-time purchase products. |
| `medias` | anyOf(array of string (uuid4), null) |  | List of file IDs. Each one must be on the same organization as the product, of type `product_media` and correctly uploaded. |
| `attached_custom_fields` | array of `AttachedCustomFieldCreate` |  | List of custom fields to attach. |
| `organization_id` | anyOf(string (uuid4), null) |  | The ID of the organization owning the product. **Required unless you use an organization token.** |
| `recurring_interval` | null |  | States that the product is a one-time purchase. |
| `recurring_interval_count` | null |  | One-time products don't have a recurring interval count. |

## ProductCreateRecurring

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `name` | string | yes | The name of the product. |
| `description` | anyOf(string, null) |  | The description of the product. |
| `visibility` | `ProductVisibility` |  | The visibility of the product. |
| `prices` | array of oneOf(`ProductPriceFixedCreate`, `ProductPriceCustomCreate`, `ProductPriceSeatBasedCreate`, `ProductPriceUnitBasedCreate`, `ProductPriceMeteredUnitCreate`, `ProductPriceMeteredTiersCreate`) | yes | List of available prices for this product. It may combine at most one fixed price with one seat-based price (billed as `fixed + seat_charge`), or contain a single custom or free price, plus any number of metered prices. A free price cannot be combined with other prices, and a custom price cannot be combined with a fixed or seat-based price. Metered prices are not supported on one-time purchase products. |
| `medias` | anyOf(array of string (uuid4), null) |  | List of file IDs. Each one must be on the same organization as the product, of type `product_media` and correctly uploaded. |
| `attached_custom_fields` | array of `AttachedCustomFieldCreate` |  | List of custom fields to attach. |
| `organization_id` | anyOf(string (uuid4), null) |  | The ID of the organization owning the product. **Required unless you use an organization token.** |
| `trial_interval` | anyOf(`TrialInterval`, null) |  | The interval unit for the trial period. |
| `trial_interval_count` | anyOf(integer, null) |  | The number of interval units for the trial period. |
| `recurring_interval` | `RecurringInterval` | yes | The recurring interval of the product. |
| `recurring_interval_count` | integer |  | Number of interval units of the subscription. If this is set to 1 the charge will happen every interval (e.g. every month), if set to 2 it will be every other month, and so on. |
| `meter_interval` | anyOf(`RecurringInterval`, null) |  | Optional meter cycle, independent of the billing interval. When set, overage settlement, meter resets and meter-credit grants run on this cadence rather than the billing interval — e.g. yearly billing with monthly credits. It must evenly divide the billing interval. If `None`, metered concerns follow the billing interval. **Once set, it can't be changed.** |
| `meter_interval_count` | anyOf(integer, null) |  | Number of meter interval units. Defaults to 1 when `meter_interval` is set. Ignored when `meter_interval` is `None`. |

## ProductMediaFileCreate

Schema to create a file to be used as a product media file.

| Field | Type | Required | Description |
|---|---|---|---|
| `organization_id` | anyOf(string (uuid4), null) |  |  |
| `name` | string | yes |  |
| `mime_type` | string | yes | MIME type of the file. Only images are supported for this type of file. |
| `size` | integer | yes | Size of the file. A maximum of 10 MB is allowed for this type of file. |
| `checksum_sha256_base64` | anyOf(string, null) |  |  |
| `upload` | `S3FileCreateMultipart` | yes |  |
| `service` | string | yes |  |
| `version` | anyOf(string, null) |  |  |

## ProductMediaFileRead

File to be used as a product media file.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `organization_id` | string (uuid4) | yes |  |
| `name` | string | yes |  |
| `path` | string | yes |  |
| `mime_type` | string | yes |  |
| `size` | integer | yes |  |
| `storage_version` | anyOf(string, null) | yes |  |
| `checksum_etag` | anyOf(string, null) | yes |  |
| `checksum_sha256_base64` | anyOf(string, null) | yes |  |
| `checksum_sha256_hex` | anyOf(string, null) | yes |  |
| `last_modified_at` | anyOf(string (date-time), null) | yes |  |
| `version` | anyOf(string, null) | yes |  |
| `service` | string | yes |  |
| `is_uploaded` | boolean | yes |  |
| `created_at` | string (date-time) | yes |  |
| `size_readable` | string | yes |  |
| `public_url` | string | yes |  |

## ProductNotDeletable

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## ProductPrice

Type: oneOf(`ProductPriceFixed`, `ProductPriceCustom`, `ProductPriceSeatBased`, `ProductPriceUnitBased`, `ProductPriceMeteredUnit`, `ProductPriceMeteredTiers`)

## ProductPriceCustom

A pay-what-you-want price for a product.

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the price. |
| `source` | `ProductPriceSource` | yes | The source of the price . `catalog` is a predefined price, while `ad_hoc` is a price created dynamically on a Checkout session. |
| `amount_type` | string | yes |  |
| `price_currency` | string | yes | The currency in which the customer will be charged. |
| `tax_behavior` | anyOf(`TaxBehaviorOption`, null) | yes | The tax behavior of the price. If null, it defaults to the organization's default tax behavior. |
| `is_archived` | boolean | yes | Whether the price is archived and no longer available. |
| `product_id` | string (uuid4) | yes | The ID of the product owning the price. |
| `minimum_amount` | integer | yes | The minimum amount the customer can pay. If 0, the price is 'free or pay what you want'. |
| `maximum_amount` | anyOf(integer, null) | yes | The maximum amount the customer can pay. |
| `preset_amount` | anyOf(integer, null) | yes | The initial amount shown to the customer. |

## ProductPriceCustomCreate

Schema to create a pay-what-you-want price.

| Field | Type | Required | Description |
|---|---|---|---|
| `amount_type` | string | yes |  |
| `price_currency` | `PresentmentCurrency` |  | The currency in which the customer will be charged. |
| `tax_behavior` | anyOf(`TaxBehaviorOption`, null) |  | The tax behavior of the price. If not set, it will default to the organization's default tax behavior. |
| `minimum_amount` | integer |  | The minimum amount the customer can pay. If set to 0, the price is 'free or pay what you want' and $0 is accepted. If set to a value below the minimum price amount for the currency, it will be rejected. Defaults to the minimum price amount for the currency. Minimum per currency: - USD: 0.5 - AED: 2 - ALL: 50 - AMD: 200 - AOA: 500 - ARS: 750 - AUD: 0.7 - AWG: 1 - AZN: 1 - BAM: 1 - BBD: 2 - BDT: 70 - BIF: 2,000 - BMD: 1 - BND: 1 - BOB: 5 - BRL: 2.5 - BSD: 1 - BWP: 10 - BZD: 2 - CAD: 0.7 - CDF: 2,000 - CHF: 0.5 - CLP: 500 - CNY: 5 - COP: 2,000 - CRC: 300 - CVE: 50 - CZK: 15 - DJF: 100 - DKK: 3.2 - DOP: 40 - DZD: 70 - EGP: 30 - ETB: 80 - EUR: 0.5 - FJD: 2 - FKP: 1 - GBP: 0.4 - GEL: 2 - GNF: 5,000 - GIP: 1 - GMD: 40 - GTQ: 5 - GYD: 200 - HKD: 4 - HNL: 20 - HTG: 70 - HUF: 175 - IDR: 9,000 - ILS: 1.5 - INR: 60 - ISK: 70 - JMD: 80 - JPY: 80 - KES: 70 - KGS: 50 - KHR: 3,000 - KMF: 500 - KRW: 800 - KYD: 1 - KZT: 300 - LAK: 20,000 - LKR: 200 - LRD: 100 - LSL: 10 - MAD: 5 - MDL: 10 - MGA: 3,000 - MKD: 50 - MNT: 2,000 - MOP: 5 - MUR: 50 - MVR: 8 - MXN: 9 - MWK: 1,000 - MYR: 2 - MZN: 50 - NAD: 10 - NGN: 700 - NIO: 20 - NOK: 5 - NPR: 80 - NZD: 0.9 - PAB: 1 - PEN: 2 - PGK: 3 - PHP: 35 - PKR: 200 - PLN: 2 - PYG: 4,000 - QAR: 2 - RON: 2.5 - RSD: 60 - RWF: 1,000 - SAR: 2 - SBD: 4 - SCR: 8 - SEK: 5 - SGD: 0.7 - SHP: 1 - SOS: 500 - SRD: 20 - SZL: 10 - THB: 20 - TJS: 5 - TOP: 2 - TRY: 30 - TTD: 4 - TWD: 20 - TZS: 2,000 - UAH: 30 - UGX: 2,000 - UYU: 20 - UZS: 7,000 - VND: 20,000 - VUV: 100 - WST: 2 - XAF: 500 - XCD: 2 - XCG: 1 - XOF: 500 - XPF: 100 - YER: 200 - ZAR: 9 - ZMW: 10 - Other currencies: 50 minor units |
| `maximum_amount` | anyOf(integer, null) |  | The maximum amount the customer can pay. Maximum per currency: - USD: 999,999.99 - EUR: 999,999.99 - GBP: 999,999.99 - ARS: 1,400,000 - CDF: 2,800,000 - COP: 4,000,000 - IDR: 16,000,000 - KHR: 4,000,000 - LAK: 21,000,000 - MNT: 3,500,000 - MWK: 1,750,000 - NGN: 1,550,000 - TZS: 2,500,000 - UGX: 3,700,000 - UZS: 12,500,000 - Other currencies: 99,999,999 minor units |
| `preset_amount` | anyOf(integer, null) |  | The initial amount shown to the customer. If 0, the customer will see $0 as the default. If set to a value below the minimum price amount for the currency, it will be rejected.Minimum per currency: - USD: 0.5 - AED: 2 - ALL: 50 - AMD: 200 - AOA: 500 - ARS: 750 - AUD: 0.7 - AWG: 1 - AZN: 1 - BAM: 1 - BBD: 2 - BDT: 70 - BIF: 2,000 - BMD: 1 - BND: 1 - BOB: 5 - BRL: 2.5 - BSD: 1 - BWP: 10 - BZD: 2 - CAD: 0.7 - CDF: 2,000 - CHF: 0.5 - CLP: 500 - CNY: 5 - COP: 2,000 - CRC: 300 - CVE: 50 - CZK: 15 - DJF: 100 - DKK: 3.2 - DOP: 40 - DZD: 70 - EGP: 30 - ETB: 80 - EUR: 0.5 - FJD: 2 - FKP: 1 - GBP: 0.4 - GEL: 2 - GNF: 5,000 - GIP: 1 - GMD: 40 - GTQ: 5 - GYD: 200 - HKD: 4 - HNL: 20 - HTG: 70 - HUF: 175 - IDR: 9,000 - ILS: 1.5 - INR: 60 - ISK: 70 - JMD: 80 - JPY: 80 - KES: 70 - KGS: 50 - KHR: 3,000 - KMF: 500 - KRW: 800 - KYD: 1 - KZT: 300 - LAK: 20,000 - LKR: 200 - LRD: 100 - LSL: 10 - MAD: 5 - MDL: 10 - MGA: 3,000 - MKD: 50 - MNT: 2,000 - MOP: 5 - MUR: 50 - MVR: 8 - MXN: 9 - MWK: 1,000 - MYR: 2 - MZN: 50 - NAD: 10 - NGN: 700 - NIO: 20 - NOK: 5 - NPR: 80 - NZD: 0.9 - PAB: 1 - PEN: 2 - PGK: 3 - PHP: 35 - PKR: 200 - PLN: 2 - PYG: 4,000 - QAR: 2 - RON: 2.5 - RSD: 60 - RWF: 1,000 - SAR: 2 - SBD: 4 - SCR: 8 - SEK: 5 - SGD: 0.7 - SHP: 1 - SOS: 500 - SRD: 20 - SZL: 10 - THB: 20 - TJS: 5 - TOP: 2 - TRY: 30 - TTD: 4 - TWD: 20 - TZS: 2,000 - UAH: 30 - UGX: 2,000 - UYU: 20 - UZS: 7,000 - VND: 20,000 - VUV: 100 - WST: 2 - XAF: 500 - XCD: 2 - XCG: 1 - XOF: 500 - XPF: 100 - YER: 200 - ZAR: 9 - ZMW: 10 - Other currencies: 50 minor units |

## ProductPriceFixed

A fixed price for a product.

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the price. |
| `source` | `ProductPriceSource` | yes | The source of the price . `catalog` is a predefined price, while `ad_hoc` is a price created dynamically on a Checkout session. |
| `amount_type` | string | yes |  |
| `price_currency` | string | yes | The currency in which the customer will be charged. |
| `tax_behavior` | anyOf(`TaxBehaviorOption`, null) | yes | The tax behavior of the price. If null, it defaults to the organization's default tax behavior. |
| `is_archived` | boolean | yes | Whether the price is archived and no longer available. |
| `product_id` | string (uuid4) | yes | The ID of the product owning the price. |
| `price_amount` | integer | yes | The price in cents. |

## ProductPriceFixedCreate

Schema to create a fixed price.

| Field | Type | Required | Description |
|---|---|---|---|
| `amount_type` | string | yes |  |
| `price_currency` | `PresentmentCurrency` |  | The currency in which the customer will be charged. |
| `tax_behavior` | anyOf(`TaxBehaviorOption`, null) |  | The tax behavior of the price. If not set, it will default to the organization's default tax behavior. |
| `price_amount` | integer | yes | The price in cents. Set to `0` for a free price. Minimum amounts per currency: - USD: 0.5 - AED: 2 - ALL: 50 - AMD: 200 - AOA: 500 - ARS: 750 - AUD: 0.7 - AWG: 1 - AZN: 1 - BAM: 1 - BBD: 2 - BDT: 70 - BIF: 2,000 - BMD: 1 - BND: 1 - BOB: 5 - BRL: 2.5 - BSD: 1 - BWP: 10 - BZD: 2 - CAD: 0.7 - CDF: 2,000 - CHF: 0.5 - CLP: 500 - CNY: 5 - COP: 2,000 - CRC: 300 - CVE: 50 - CZK: 15 - DJF: 100 - DKK: 3.2 - DOP: 40 - DZD: 70 - EGP: 30 - ETB: 80 - EUR: 0.5 - FJD: 2 - FKP: 1 - GBP: 0.4 - GEL: 2 - GNF: 5,000 - GIP: 1 - GMD: 40 - GTQ: 5 - GYD: 200 - HKD: 4 - HNL: 20 - HTG: 70 - HUF: 175 - IDR: 9,000 - ILS: 1.5 - INR: 60 - ISK: 70 - JMD: 80 - JPY: 80 - KES: 70 - KGS: 50 - KHR: 3,000 - KMF: 500 - KRW: 800 - KYD: 1 - KZT: 300 - LAK: 20,000 - LKR: 200 - LRD: 100 - LSL: 10 - MAD: 5 - MDL: 10 - MGA: 3,000 - MKD: 50 - MNT: 2,000 - MOP: 5 - MUR: 50 - MVR: 8 - MXN: 9 - MWK: 1,000 - MYR: 2 - MZN: 50 - NAD: 10 - NGN: 700 - NIO: 20 - NOK: 5 - NPR: 80 - NZD: 0.9 - PAB: 1 - PEN: 2 - PGK: 3 - PHP: 35 - PKR: 200 - PLN: 2 - PYG: 4,000 - QAR: 2 - RON: 2.5 - RSD: 60 - RWF: 1,000 - SAR: 2 - SBD: 4 - SCR: 8 - SEK: 5 - SGD: 0.7 - SHP: 1 - SOS: 500 - SRD: 20 - SZL: 10 - THB: 20 - TJS: 5 - TOP: 2 - TRY: 30 - TTD: 4 - TWD: 20 - TZS: 2,000 - UAH: 30 - UGX: 2,000 - UYU: 20 - UZS: 7,000 - VND: 20,000 - VUV: 100 - WST: 2 - XAF: 500 - XCD: 2 - XCG: 1 - XOF: 500 - XPF: 100 - YER: 200 - ZAR: 9 - ZMW: 10 - Other currencies: 50 minor units |

## ProductPriceMeter

A meter associated to a metered price.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `name` | string | yes | The name of the meter. |
| `unit` | `MeterUnit` | yes | The unit of the meter. |
| `custom_label` | anyOf(string, null) | yes | The label for the custom unit. |
| `custom_multiplier` | anyOf(integer, null) | yes | The multiplier to convert from base unit to display scale. |

## ProductPriceMeteredTiers

A metered, usage-based, price for a product, billed from tiers.

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the price. |
| `source` | `ProductPriceSource` | yes | The source of the price . `catalog` is a predefined price, while `ad_hoc` is a price created dynamically on a Checkout session. |
| `amount_type` | string | yes |  |
| `price_currency` | string | yes | The currency in which the customer will be charged. |
| `tax_behavior` | anyOf(`TaxBehaviorOption`, null) | yes | The tax behavior of the price. If null, it defaults to the organization's default tax behavior. |
| `is_archived` | boolean | yes | Whether the price is archived and no longer available. |
| `product_id` | string (uuid4) | yes | The ID of the product owning the price. |
| `cap_amount` | anyOf(integer, null) | yes | The maximum amount in cents that can be charged, regardless of the number of units consumed. |
| `meter_id` | string (uuid4) | yes | The ID of the meter associated to the price. |
| `meter` | `ProductPriceMeter` | yes | The meter associated to the price. |
| `tiers` | `Tiers` | yes | The pricing tiers based on consumed units. |

## ProductPriceMeteredTiersCreate

Schema to create a metered price billed from tiers on consumed units.

| Field | Type | Required | Description |
|---|---|---|---|
| `amount_type` | string | yes |  |
| `price_currency` | `PresentmentCurrency` |  | The currency in which the customer will be charged. |
| `tax_behavior` | anyOf(`TaxBehaviorOption`, null) |  | The tax behavior of the price. If not set, it will default to the organization's default tax behavior. |
| `meter_id` | string (uuid4) | yes | The ID of the meter associated to the price. |
| `tiers` | `TiersInput` | yes | Tiered pricing based on consumed units. |
| `cap_amount` | anyOf(integer, null) |  | Optional maximum amount in cents that can be charged, regardless of the number of units consumed. |

## ProductPriceMeteredUnit

A metered, usage-based, price for a product, with a fixed unit price.

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the price. |
| `source` | `ProductPriceSource` | yes | The source of the price . `catalog` is a predefined price, while `ad_hoc` is a price created dynamically on a Checkout session. |
| `amount_type` | string | yes |  |
| `price_currency` | string | yes | The currency in which the customer will be charged. |
| `tax_behavior` | anyOf(`TaxBehaviorOption`, null) | yes | The tax behavior of the price. If null, it defaults to the organization's default tax behavior. |
| `is_archived` | boolean | yes | Whether the price is archived and no longer available. |
| `product_id` | string (uuid4) | yes | The ID of the product owning the price. |
| `cap_amount` | anyOf(integer, null) | yes | The maximum amount in cents that can be charged, regardless of the number of units consumed. |
| `meter_id` | string (uuid4) | yes | The ID of the meter associated to the price. |
| `meter` | `ProductPriceMeter` | yes | The meter associated to the price. |
| `unit_amount` | string | yes | The price per unit in cents. |

## ProductPriceMeteredUnitCreate

Schema to create a metered price with a fixed unit price.

| Field | Type | Required | Description |
|---|---|---|---|
| `amount_type` | string | yes |  |
| `price_currency` | `PresentmentCurrency` |  | The currency in which the customer will be charged. |
| `tax_behavior` | anyOf(`TaxBehaviorOption`, null) |  | The tax behavior of the price. If not set, it will default to the organization's default tax behavior. |
| `meter_id` | string (uuid4) | yes | The ID of the meter associated to the price. |
| `unit_amount` | anyOf(number, string) | yes | The price per unit in cents. Supports up to 12 decimal places. |
| `cap_amount` | anyOf(integer, null) |  | Optional maximum amount in cents that can be charged, regardless of the number of units consumed. |

## ProductPriceSeatBased

A seat-based price for a product.

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the price. |
| `source` | `ProductPriceSource` | yes | The source of the price . `catalog` is a predefined price, while `ad_hoc` is a price created dynamically on a Checkout session. |
| `amount_type` | string | yes |  |
| `price_currency` | string | yes | The currency in which the customer will be charged. |
| `tax_behavior` | anyOf(`TaxBehaviorOption`, null) | yes | The tax behavior of the price. If null, it defaults to the organization's default tax behavior. |
| `is_archived` | boolean | yes | Whether the price is archived and no longer available. |
| `product_id` | string (uuid4) | yes | The ID of the product owning the price. |
| `seat_tiers` | `ProductPriceSeatTiers-Output` | yes | Tiered pricing based on seat quantity |

## ProductPriceSeatBasedCreate

Schema to create a seat-based price with volume-based tiers.

| Field | Type | Required | Description |
|---|---|---|---|
| `amount_type` | string | yes |  |
| `price_currency` | `PresentmentCurrency` |  | The currency in which the customer will be charged. |
| `tax_behavior` | anyOf(`TaxBehaviorOption`, null) |  | The tax behavior of the price. If not set, it will default to the organization's default tax behavior. |
| `seat_tiers` | `ProductPriceSeatTiers-Input` | yes | Tiered pricing based on seat quantity |

## ProductPriceSeatTier

A pricing tier for seat-based pricing.

| Field | Type | Required | Description |
|---|---|---|---|
| `min_seats` | integer | yes | Minimum number of seats (inclusive) |
| `max_seats` | anyOf(integer, null) |  | Maximum number of seats (inclusive). None for unlimited. |
| `price_per_seat` | integer | yes | Price per seat in cents for this tier |

## ProductPriceSeatTiers-Input

List of pricing tiers for seat-based pricing.

The minimum and maximum seat limits are derived from the tiers:
- minimum_seats = first tier's min_seats
- maximum_seats = last tier's max_seats (None for unlimited)

| Field | Type | Required | Description |
|---|---|---|---|
| `seat_tier_type` | `SeatTierType` |  | How tiers are applied. 'volume' prices all seats at the matching tier's rate. 'graduated' prices each tier's range independently. |
| `tiers` | array of `ProductPriceSeatTier` | yes | List of pricing tiers |

## ProductPriceSeatTiers-Output

List of pricing tiers for seat-based pricing.

The minimum and maximum seat limits are derived from the tiers:
- minimum_seats = first tier's min_seats
- maximum_seats = last tier's max_seats (None for unlimited)

| Field | Type | Required | Description |
|---|---|---|---|
| `seat_tier_type` | `SeatTierType` |  | How tiers are applied. 'volume' prices all seats at the matching tier's rate. 'graduated' prices each tier's range independently. |
| `tiers` | array of `ProductPriceSeatTier` | yes | List of pricing tiers |
| `minimum_seats` | integer | yes | Minimum number of seats required for purchase, derived from first tier. |
| `maximum_seats` | anyOf(integer, null) | yes | Maximum number of seats allowed for purchase, derived from last tier. None for unlimited. |

## ProductPriceSource

Type: string enum: catalog, ad_hoc

## ProductPriceType

Type: string enum: one_time, recurring

## ProductPriceUnitBased

A unit-based price for a product: the buyer picks a quantity of units,
pays for it up-front. On subscriptions, quantity changes are prorated.

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the price. |
| `source` | `ProductPriceSource` | yes | The source of the price . `catalog` is a predefined price, while `ad_hoc` is a price created dynamically on a Checkout session. |
| `amount_type` | string | yes |  |
| `price_currency` | string | yes | The currency in which the customer will be charged. |
| `tax_behavior` | anyOf(`TaxBehaviorOption`, null) | yes | The tax behavior of the price. If null, it defaults to the organization's default tax behavior. |
| `is_archived` | boolean | yes | Whether the price is archived and no longer available. |
| `product_id` | string (uuid4) | yes | The ID of the product owning the price. |
| `tiers` | `Tiers` | yes | Tiered pricing based on the purchased unit quantity. |
| `minimum_units` | anyOf(integer, null) | yes | The minimum purchasable quantity (inclusive). |
| `unit_label` | anyOf(object, null) | yes | Per-locale unit nouns shown at checkout and on invoices. `null` defaults to "unit"/"units". |
| `maximum_units` | anyOf(integer, null) | yes | The maximum purchasable quantity, from the last tier's bound. `null` for unlimited. |

## ProductPriceUnitBasedCreate

Schema to create a unit-based price: the buyer picks a quantity of units,
pays for it up-front. On subscriptions, quantity changes are prorated.

| Field | Type | Required | Description |
|---|---|---|---|
| `amount_type` | string | yes |  |
| `price_currency` | `PresentmentCurrency` |  | The currency in which the customer will be charged. |
| `tax_behavior` | anyOf(`TaxBehaviorOption`, null) |  | The tax behavior of the price. If not set, it will default to the organization's default tax behavior. |
| `tiers` | `TiersInput` | yes | Tiered pricing based on the purchased unit quantity. |
| `minimum_units` | anyOf(integer, null) |  | The minimum purchasable quantity (inclusive). Defaults to 1 when not set. |
| `unit_label` | anyOf(object, null) |  | Per-locale unit nouns shown at checkout and on invoices. `{"en": {"=1": "device", "other": "devices"}}`. Defaults to "unit"/"units" when unset. |

## ProductSortProperty

Type: string enum: created_at, -created_at, name, -name, price_amount_type, -price_amount_type, price_amount, -price_amount

## ProductUpdate

Schema to update a product.

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `trial_interval` | anyOf(`TrialInterval`, null) |  | The interval unit for the trial period. |
| `trial_interval_count` | anyOf(integer, null) |  | The number of interval units for the trial period. |
| `name` | anyOf(string, null) |  |  |
| `description` | anyOf(string, null) |  | The description of the product. |
| `is_archived` | anyOf(boolean, null) |  | Whether the product is archived. If `true`, the product won't be available for purchase anymore. Existing customers will still have access to their benefits, and subscriptions will continue normally. |
| `visibility` | anyOf(`ProductVisibility`, null) |  | The visibility of the product. |
| `prices` | anyOf(array of anyOf(`ExistingProductPrice`, oneOf(`ProductPriceFixedCreate`, `ProductPriceCustomCreate`, `ProductPriceSeatBasedCreate`, `ProductPriceUnitBasedCreate`, `ProductPriceMeteredUnitCreate`, `ProductPriceMeteredTiersCreate`)), null) |  | List of available prices for this product. If you want to keep existing prices, include them in the list as an `ExistingProductPrice` object. |
| `medias` | anyOf(array of string (uuid4), null) |  | List of file IDs. Each one must be on the same organization as the product, of type `product_media` and correctly uploaded. |
| `attached_custom_fields` | anyOf(array of `AttachedCustomFieldCreate`, null) |  |  |
| `recurring_interval` | anyOf(`RecurringInterval`, null) |  | The recurring interval of the product. If `None`, the product is a one-time purchase. **Can only be set on legacy recurring products. Once set, it can't be changed.** |
| `recurring_interval_count` | anyOf(integer, null) |  | Number of interval units of the subscription. If this is set to 1 the charge will happen every interval (e.g. every month), if set to 2 it will be every other month, and so on. Once set, it can't be changed.** |

## ProductVisibility

Type: string enum: draft, private, public

## PropertyAggregation

| Field | Type | Required | Description |
|---|---|---|---|
| `func` | string enum: sum, max, min, avg | yes |  |
| `property` | string | yes |  |

## RecurringInterval

Type: string enum: day, week, month, year

## RefreshTokenRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `grant_type` | string | yes |  |
| `client_id` | string | yes |  |
| `client_secret` | string | yes |  |
| `refresh_token` | string | yes |  |

## Refund

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `metadata` | `MetadataOutputType` | yes |  |
| `status` | `RefundStatus` | yes |  |
| `reason` | `RefundReason` | yes |  |
| `amount` | integer | yes |  |
| `tax_amount` | integer | yes |  |
| `currency` | string | yes |  |
| `organization_id` | string (uuid4) | yes |  |
| `order_id` | string (uuid4) | yes |  |
| `subscription_id` | anyOf(string (uuid4), null) | yes |  |
| `customer_id` | string (uuid4) | yes |  |
| `revoke_benefits` | boolean | yes |  |
| `dispute` | anyOf(`RefundDispute`, null) | yes |  |

## RefundCreate

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `order_id` | string (uuid4) | yes |  |
| `reason` | string enum: duplicate, fraudulent, customer_request, service_disruption, satisfaction_guarantee, other | yes | Reason for the refund. |
| `amount` | integer | yes | Amount to refund in cents. Minimum is 1. |
| `comment` | anyOf(string, null) |  | An internal comment about the refund. |
| `revoke_benefits` | boolean |  | Should this refund trigger the associated customer benefits to be revoked? **Note:** Only allowed in case the `order` is a one-time purchase. Subscriptions automatically revoke customer benefits once the subscription itself is revoked, i.e fully canceled. |

## RefundDispute

Dispute associated with a refund,
in case we prevented a dispute by issuing a refund.

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `status` | `DisputeStatus` | yes | Status of the dispute. `prevented` means we issued a refund before the dispute was escalated, avoiding any fees. |
| `resolved` | boolean | yes | Whether the dispute has been resolved (won or lost). |
| `closed` | boolean | yes | Whether the dispute is closed (prevented, won, or lost). |
| `amount` | integer | yes | Amount in cents disputed. |
| `tax_amount` | integer | yes | Tax amount in cents disputed. |
| `currency` | string | yes | Currency code of the dispute. |
| `reason` | anyOf(string, null) | yes | The reason for the dispute as reported by the card network (e.g. `fraudulent`, `product_not_received`). `None` until the processor reports it. |
| `evidence_due_by` | anyOf(string (date-time), null) | yes | Deadline to submit evidence in response to the dispute. `None` when no response is required. |
| `past_due` | boolean | yes | Whether the evidence submission deadline has passed. |
| `order_id` | string (uuid4) | yes | The ID of the order associated with the dispute. |
| `payment_id` | string (uuid4) | yes | The ID of the payment associated with the dispute. |

## RefundPaymentAlreadyRefundedByStripe

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## RefundReason

Type: string enum: duplicate, fraudulent, customer_request, service_disruption, satisfaction_guarantee, dispute_prevention, tax_refund, vat_reverse_charge_correction, other

## RefundSortProperty

Type: string enum: created_at, -created_at, amount, -amount

## RefundStatus

Type: string enum: pending, succeeded, failed, canceled

## RefundedAlready

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## ResourceNotFound

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## RevokeTokenRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `token` | string | yes |  |
| `token_type_hint` | anyOf(string enum: access_token, refresh_token, null) |  |  |
| `client_id` | anyOf(string, null) |  |  |
| `client_secret` | anyOf(string, null) |  |  |

## RevokeTokenResponse

Type: object

## RotateNotPermitted

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## RotatedLicenseKey

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `organization_id` | string (uuid4) | yes |  |
| `customer_id` | string (uuid4) | yes |  |
| `customer` | `LicenseKeyCustomer` | yes |  |
| `member_id` | anyOf(string (uuid4), null) | yes | The ID of the seat member holding this key, if any. |
| `member` | anyOf(`LicenseKeyMember`, null) | yes | The seat member holding this key. Set for keys granted through a seat-based product; `null` for keys granted to the customer directly. |
| `benefit_id` | string (uuid4) | yes | The benefit ID. |
| `key` | string | yes |  |
| `display_key` | string | yes |  |
| `status` | string enum: granted, disabled | yes |  |
| `limit_activations` | anyOf(integer, null) | yes |  |
| `usage` | integer | yes |  |
| `limit_usage` | anyOf(integer, null) | yes |  |
| `validations` | integer | yes |  |
| `last_validated_at` | anyOf(string (date-time), null) | yes |  |
| `expires_at` | anyOf(string (date-time), null) | yes |  |

## S3DownloadURL

| Field | Type | Required | Description |
|---|---|---|---|
| `url` | string | yes |  |
| `headers` | object |  |  |
| `expires_at` | string (date-time) | yes |  |

## S3FileCreateMultipart

| Field | Type | Required | Description |
|---|---|---|---|
| `parts` | array of `S3FileCreatePart` | yes |  |

## S3FileCreatePart

| Field | Type | Required | Description |
|---|---|---|---|
| `number` | integer | yes |  |
| `chunk_start` | integer | yes |  |
| `chunk_end` | integer | yes |  |
| `checksum_sha256_base64` | anyOf(string, null) |  |  |

## S3FileUploadCompletedPart

| Field | Type | Required | Description |
|---|---|---|---|
| `number` | integer | yes |  |
| `checksum_etag` | string | yes |  |
| `checksum_sha256_base64` | anyOf(string, null) | yes |  |

## S3FileUploadMultipart

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes |  |
| `path` | string | yes |  |
| `parts` | array of `S3FileUploadPart` | yes |  |

## S3FileUploadPart

| Field | Type | Required | Description |
|---|---|---|---|
| `number` | integer | yes |  |
| `chunk_start` | integer | yes |  |
| `chunk_end` | integer | yes |  |
| `checksum_sha256_base64` | anyOf(string, null) |  |  |
| `url` | string | yes |  |
| `expires_at` | string (date-time) | yes |  |
| `headers` | object |  |  |

## SSOEnforcementRequiresConnection

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## Scope

Type: string enum: openid, profile, email, user:read, user:write, identity_tokens:write, organizations:read, organizations:write, custom_fields:read, custom_fields:write, discounts:read, discounts:write

## SeatAssign

| Field | Type | Required | Description |
|---|---|---|---|
| `subscription_id` | anyOf(string (uuid), null) |  | Subscription ID. Required if neither order_id nor checkout_id is provided. |
| `order_id` | anyOf(string (uuid), null) |  | Order ID for one-time purchases. Required if subscription_id is not provided. |
| `email` | anyOf(string (email), null) |  | Email of the customer to assign the seat to |
| `external_customer_id` | anyOf(string, null) |  | External customer ID for the seat assignment |
| `customer_id` | anyOf(string (uuid), null) |  | Customer ID for the seat assignment |
| `external_member_id` | anyOf(string, null) |  | External member ID for the seat assignment. Can be used alone (lookup existing member) or with email (create/validate member). |
| `member_id` | anyOf(string (uuid), null) |  | Member ID for the seat assignment. |
| `metadata` | anyOf(object, null) |  | Additional metadata for the seat (max 10 keys, 1KB total) |
| `immediate_claim` | boolean |  | If true, the seat will be immediately claimed without sending an invitation email. API-only feature. |

## SeatClaim

| Field | Type | Required | Description |
|---|---|---|---|
| `invitation_token` | string | yes | Invitation token to claim the seat |

## SeatClaimInfo

Read-only information about a seat claim invitation.
Safe for email scanners - no side effects when fetched.

| Field | Type | Required | Description |
|---|---|---|---|
| `product_name` | string | yes | Name of the product |
| `product_id` | string (uuid) | yes | ID of the product |
| `organization_name` | string | yes | Name of the organization |
| `organization_slug` | string | yes | Slug of the organization |
| `customer_email` | string | yes | Email of the customer assigned to this seat |
| `can_claim` | boolean | yes | Whether the seat can be claimed |

## SeatStatus

Type: string enum: pending, claimed, revoked

## SeatTierType

Type: string enum: volume, graduated

## SeatsList

| Field | Type | Required | Description |
|---|---|---|---|
| `seats` | array of `CustomerSeat` | yes | List of seats |
| `available_seats` | integer | yes | Number of available seats |
| `total_seats` | integer | yes | Total number of seats for the subscription |

## SubType

Type: string enum: user, organization

## Subscription

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `amount` | integer | yes | The amount of the subscription. |
| `currency` | string | yes | The currency of the subscription. |
| `recurring_interval` | `RecurringInterval` | yes | The interval at which the subscription recurs. |
| `recurring_interval_count` | integer | yes | Number of interval units of the subscription. If this is set to 1 the charge will happen every interval (e.g. every month), if set to 2 it will be every other month, and so on. |
| `status` | `SubscriptionStatus` | yes | The status of the subscription. |
| `current_period_start` | string (date-time) | yes | The start timestamp of the current billing period. |
| `current_period_end` | string (date-time) | yes | The end timestamp of the current billing period. |
| `current_meter_period_start` | anyOf(string (date-time), null) | yes | The start timestamp of the current meter period, if the product has a meter cycle set. Metered credits are granted and overage is settled on this cadence. |
| `current_meter_period_end` | anyOf(string (date-time), null) | yes | The end timestamp of the current meter period, if the product has a meter cycle set. This is when credits next renew. |
| `trial_start` | anyOf(string (date-time), null) | yes | The start timestamp of the trial period, if any. |
| `trial_end` | anyOf(string (date-time), null) | yes | The end timestamp of the trial period, if any. |
| `cancel_at_period_end` | boolean | yes | Whether the subscription will be canceled at the end of the current period. |
| `canceled_at` | anyOf(string (date-time), null) | yes | The timestamp when the subscription was canceled. The subscription might still be active if `cancel_at_period_end` is `true`. |
| `started_at` | anyOf(string (date-time), null) | yes | The timestamp when the subscription started. |
| `ends_at` | anyOf(string (date-time), null) | yes | The timestamp when the subscription will end. |
| `ended_at` | anyOf(string (date-time), null) | yes | The timestamp when the subscription ended. |
| `past_due_at` | anyOf(string (date-time), null) |  | The timestamp when the subscription entered `past_due` status. |
| `pause_at_period_end` | boolean | yes | Whether the subscription will be paused at the end of the current period. |
| `paused_at` | anyOf(string (date-time), null) | yes | The timestamp when the subscription was paused. |
| `resumes_at` | anyOf(string (date-time), null) | yes | The timestamp when a paused subscription is scheduled to automatically resume, if set. |
| `customer_id` | string (uuid4) | yes | The ID of the subscribed customer. |
| `product_id` | string (uuid4) | yes | The ID of the subscribed product. |
| `discount_id` | anyOf(string (uuid4), null) | yes | The ID of the applied discount, if any. |
| `checkout_id` | anyOf(string (uuid4), null) | yes |  |
| `seats` | anyOf(integer, null) |  | The number of seats for seat-based subscriptions. None for non-seat subscriptions. |
| `units` | anyOf(integer, null) | yes | The number of units for unit-based subscriptions. None for non-unit subscriptions. |
| `customer_cancellation_reason` | anyOf(`CustomerCancellationReason`, null) | yes |  |
| `customer_cancellation_comment` | anyOf(string, null) | yes |  |
| `metadata` | `MetadataOutputType` | yes |  |
| `custom_field_data` | object |  | Key-value object storing custom field values. |
| `customer` | `SubscriptionCustomer` | yes |  |
| `product` | `Product` | yes |  |
| `discount` | anyOf(oneOf(`DiscountFixedOnceForeverDurationBase`, `DiscountFixedRepeatDurationBase`, `DiscountPercentageOnceForeverDurationBase`, `DiscountPercentageRepeatDurationBase`), null) | yes |  |
| `prices` | array of oneOf(`LegacyRecurringProductPrice`, `ProductPrice`) | yes | List of enabled prices for the subscription. |
| `meters` | array of `SubscriptionMeter` | yes | List of meters associated with the subscription. |
| `pending_update` | anyOf(`PendingSubscriptionUpdate`, null) | yes | Pending subscription update that will be applied at the beginning of the next period. If `null`, there is no pending update. |

## SubscriptionBillingPeriodUpdatedEvent

An event created by Polar when a subscription billing period is updated.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `SubscriptionBillingPeriodUpdatedMetadata` | yes |  |

## SubscriptionBillingPeriodUpdatedMetadata

| Field | Type | Required | Description |
|---|---|---|---|
| `subscription_id` | string | yes |  |
| `old_period_end` | string | yes |  |
| `new_period_end` | string | yes |  |

## SubscriptionCancel

| Field | Type | Required | Description |
|---|---|---|---|
| `customer_cancellation_reason` | anyOf(`CustomerCancellationReason`, null) |  | Customer reason for cancellation. Helpful to monitor reasons behind churn for future improvements. Only set this in case your own service is requesting the reason from the customer. Or you know based on direct conversations, i.e support, with the customer. * `too_expensive`: Too expensive for the customer. * `missing_features`: Customer is missing certain features. * `switched_service`: Customer switched to another service. * `unused`: Customer is not using it enough. * `customer_service`: Customer is not satisfied with the customer service. * `low_quality`: Customer is unhappy with the quality. * `too_complex`: Customer considers the service too complicated. * `other`: Other reason(s). |
| `customer_cancellation_comment` | anyOf(string, null) |  | Customer feedback and why they decided to cancel. **IMPORTANT:** Do not use this to store internal notes! It's intended to be input from the customer and is therefore also available in their Polar purchases library. Only set this in case your own service is requesting the reason from the customer. Or you copy a message directly from a customer conversation, i.e support. |
| `cancel_at_period_end` | boolean | yes | Cancel an active subscription once the current period ends. Or uncancel a subscription currently set to be revoked at period end. |

## SubscriptionCanceledEvent

An event created by Polar when a subscription is canceled.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `SubscriptionCanceledMetadata` | yes |  |

## SubscriptionCanceledMetadata

| Field | Type | Required | Description |
|---|---|---|---|
| `subscription_id` | string | yes |  |
| `product_id` | string |  |  |
| `amount` | integer | yes |  |
| `currency` | string | yes |  |
| `recurring_interval` | string | yes |  |
| `recurring_interval_count` | integer | yes |  |
| `customer_cancellation_reason` | string |  |  |
| `customer_cancellation_comment` | string |  |  |
| `canceled_at` | string | yes |  |
| `ends_at` | string |  |  |
| `cancel_at_period_end` | boolean |  |  |

## SubscriptionCreateCustomer

Create a subscription for an existing customer.

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `product_id` | string (uuid4) | yes | The ID of the recurring product to subscribe to. Must be a free product, otherwise the customer should go through a checkout flow. |
| `customer_id` | string (uuid4) | yes | The ID of the customer to create the subscription for. |

## SubscriptionCreateExternalCustomer

Create a subscription for an existing customer identified by an external ID.

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `product_id` | string (uuid4) | yes | The ID of the recurring product to subscribe to. Must be a free product, otherwise the customer should go through a checkout flow. |
| `external_customer_id` | string | yes | The ID of the customer in your system to create the subscription for. It must already exist in Polar. |

## SubscriptionCreatedEvent

An event created by Polar when a subscription is created.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `SubscriptionCreatedMetadata` | yes |  |

## SubscriptionCreatedMetadata

| Field | Type | Required | Description |
|---|---|---|---|
| `subscription_id` | string | yes |  |
| `product_id` | string | yes |  |
| `amount` | integer | yes |  |
| `currency` | string | yes |  |
| `recurring_interval` | string | yes |  |
| `recurring_interval_count` | integer | yes |  |
| `started_at` | string | yes |  |

## SubscriptionCustomer

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the customer. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `metadata` | `MetadataOutputType` | yes |  |
| `external_id` | anyOf(string, null) |  | The ID of the customer in your system. This must be unique within the organization. Once set, it can't be updated. |
| `email` | anyOf(string, null) |  | The email address of the customer. This must be unique within the organization. |
| `email_verified` | boolean | yes | Whether the customer email address is verified. The address is automatically verified when the customer accesses the customer portal using their email address. |
| `type` | `CustomerType` | yes | The type of customer: 'individual' for single users, 'team' for customers with multiple members. |
| `name` | anyOf(string, null) | yes | The name of the customer. |
| `billing_name` | anyOf(string, null) | yes | The name that should appear on the customer's invoices. Falls back to the customer name when not explicitly set. |
| `billing_address` | anyOf(`Address`, null) | yes |  |
| `tax_id` | anyOf(array of , null) | yes |  |
| `locale` | anyOf(string, null) |  |  |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the customer. |
| `default_payment_method_id` | anyOf(string (uuid4), null) |  | The ID of the customer's default payment method, if any. Use the payment methods endpoint to retrieve its details. |
| `deleted_at` | anyOf(string (date-time), null) | yes | Timestamp for when the customer was soft deleted. |
| `first_user_event_at` | anyOf(string (date-time), null) | yes | Timestamp of the first event ingested for this customer. Can predate `created_at`, and is null if no event was ever ingested. |
| `avatar_url` | anyOf(string, null) | yes |  |

## SubscriptionCycledEvent

An event created by Polar when a subscription is cycled.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `SubscriptionCycledMetadata` | yes |  |

## SubscriptionCycledMetadata

| Field | Type | Required | Description |
|---|---|---|---|
| `subscription_id` | string | yes |  |
| `product_id` | string |  |  |
| `amount` | integer |  |  |
| `currency` | string |  |  |
| `recurring_interval` | string |  |  |
| `recurring_interval_count` | integer |  |  |

## SubscriptionLocked

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## SubscriptionMeter

Current consumption and spending for a subscription meter.

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `consumed_units` | number | yes | The number of consumed units so far in this billing period. |
| `credited_units` | integer | yes | The number of credited units so far in this billing period. |
| `amount` | integer | yes | The amount due in cents so far in this billing period. |
| `meter_id` | string (uuid4) | yes | The ID of the meter. |
| `meter` | `Meter` | yes | The meter associated with this subscription. |

## SubscriptionMigratedEvent

An event created by Polar when a subscription is migrated to Polar.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `SubscriptionMigratedMetadata` | yes |  |

## SubscriptionMigratedMetadata

| Field | Type | Required | Description |
|---|---|---|---|
| `subscription_id` | string | yes |  |
| `provider` | string | yes |  |
| `provider_subscription_id` | string | yes |  |
| `product_id` | string | yes |  |

## SubscriptionNotScheduledToCancel

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## SubscriptionPastDueEvent

An event created by Polar when a subscription becomes past due.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `SubscriptionPastDueMetadata` | yes |  |

## SubscriptionPastDueMetadata

| Field | Type | Required | Description |
|---|---|---|---|
| `subscription_id` | string | yes |  |
| `product_id` | string |  |  |
| `past_due_at` | string | yes |  |
| `amount` | integer |  |  |
| `currency` | string |  |  |
| `recurring_interval` | string |  |  |
| `recurring_interval_count` | integer |  |  |

## SubscriptionPause

| Field | Type | Required | Description |
|---|---|---|---|
| `pause_at_period_end` | boolean | yes | Pause an active subscription at the end of the current period. Or cancel a scheduled pause on a subscription set to be paused at period end. |
| `resumes_at` | anyOf(string (date-time), null) |  | Date at which the paused subscription should automatically resume. If not set, the subscription stays paused until it is resumed manually. Must be after the current period end. |

## SubscriptionPausedEvent

An event created by Polar when a subscription is paused.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `SubscriptionPausedMetadata` | yes |  |

## SubscriptionPausedMetadata

| Field | Type | Required | Description |
|---|---|---|---|
| `subscription_id` | string | yes |  |
| `product_id` | string |  |  |
| `amount` | integer |  |  |
| `currency` | string |  |  |
| `recurring_interval` | string |  |  |
| `recurring_interval_count` | integer |  |  |
| `paused_at` | string | yes |  |
| `resumes_at` | string |  |  |

## SubscriptionProductUpdatedEvent

An event created by Polar when a subscription changes the product.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `SubscriptionProductUpdatedMetadata` | yes |  |

## SubscriptionProductUpdatedMetadata

| Field | Type | Required | Description |
|---|---|---|---|
| `subscription_id` | string | yes |  |
| `old_product_id` | string | yes |  |
| `new_product_id` | string | yes |  |

## SubscriptionProrationBehavior

Type: string enum: invoice, prorate, next_period, reset

## SubscriptionReactivatedEvent

An event created by Polar when a past due subscription is recovered.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `SubscriptionReactivatedMetadata` | yes |  |

## SubscriptionReactivatedMetadata

| Field | Type | Required | Description |
|---|---|---|---|
| `subscription_id` | string | yes |  |
| `product_id` | string |  |  |
| `amount` | integer |  |  |
| `currency` | string |  |  |
| `recurring_interval` | string |  |  |
| `recurring_interval_count` | integer |  |  |

## SubscriptionReinstatedEvent

An event created by Polar when a canceled subscription is reinstated.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `SubscriptionReinstatedMetadata` | yes |  |

## SubscriptionReinstatedMetadata

| Field | Type | Required | Description |
|---|---|---|---|
| `subscription_id` | string | yes |  |
| `product_id` | string |  |  |
| `amount` | integer |  |  |
| `currency` | string |  |  |
| `recurring_interval` | string |  |  |
| `recurring_interval_count` | integer |  |  |

## SubscriptionResume

| Field | Type | Required | Description |
|---|---|---|---|
| `resume` | boolean | yes | Resume a paused subscription immediately, starting a new billing period and charging the customer. |

## SubscriptionResumedEvent

An event created by Polar when a paused subscription is resumed.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `SubscriptionResumedMetadata` | yes |  |

## SubscriptionResumedMetadata

| Field | Type | Required | Description |
|---|---|---|---|
| `subscription_id` | string | yes |  |
| `product_id` | string |  |  |
| `amount` | integer |  |  |
| `currency` | string |  |  |
| `recurring_interval` | string |  |  |
| `recurring_interval_count` | integer |  |  |

## SubscriptionRevoke

| Field | Type | Required | Description |
|---|---|---|---|
| `customer_cancellation_reason` | anyOf(`CustomerCancellationReason`, null) |  | Customer reason for cancellation. Helpful to monitor reasons behind churn for future improvements. Only set this in case your own service is requesting the reason from the customer. Or you know based on direct conversations, i.e support, with the customer. * `too_expensive`: Too expensive for the customer. * `missing_features`: Customer is missing certain features. * `switched_service`: Customer switched to another service. * `unused`: Customer is not using it enough. * `customer_service`: Customer is not satisfied with the customer service. * `low_quality`: Customer is unhappy with the quality. * `too_complex`: Customer considers the service too complicated. * `other`: Other reason(s). |
| `customer_cancellation_comment` | anyOf(string, null) |  | Customer feedback and why they decided to cancel. **IMPORTANT:** Do not use this to store internal notes! It's intended to be input from the customer and is therefore also available in their Polar purchases library. Only set this in case your own service is requesting the reason from the customer. Or you copy a message directly from a customer conversation, i.e support. |
| `revoke` | boolean | yes | Cancel and revoke an active subscription immediately |

## SubscriptionRevokedEvent

An event created by Polar when a subscription is revoked from a customer.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `SubscriptionRevokedMetadata` | yes |  |

## SubscriptionRevokedMetadata

| Field | Type | Required | Description |
|---|---|---|---|
| `subscription_id` | string | yes |  |
| `product_id` | string |  |  |
| `amount` | integer |  |  |
| `currency` | string |  |  |
| `recurring_interval` | string |  |  |
| `recurring_interval_count` | integer |  |  |

## SubscriptionSeatsUpdatedEvent

An event created by Polar when a the seats on a subscription is changed.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `SubscriptionSeatsUpdatedMetadata` | yes |  |

## SubscriptionSeatsUpdatedMetadata

| Field | Type | Required | Description |
|---|---|---|---|
| `subscription_id` | string | yes |  |
| `old_seats` | integer | yes |  |
| `new_seats` | integer | yes |  |
| `proration_behavior` | string | yes |  |

## SubscriptionSortProperty

Type: string enum: customer, -customer, status, -status, started_at, -started_at, current_period_end, -current_period_end, ended_at, -ended_at, ends_at, -ends_at

## SubscriptionStatus

Type: string enum: incomplete, incomplete_expired, trialing, active, past_due, canceled, unpaid, paused, trial_ended

## SubscriptionUncanceledEvent

An event created by Polar when a subscription cancellation is reversed.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `SubscriptionUncanceledMetadata` | yes |  |

## SubscriptionUncanceledMetadata

| Field | Type | Required | Description |
|---|---|---|---|
| `subscription_id` | string | yes |  |
| `product_id` | string | yes |  |
| `amount` | integer | yes |  |
| `currency` | string | yes |  |
| `recurring_interval` | string | yes |  |
| `recurring_interval_count` | integer | yes |  |

## SubscriptionUnitsUpdatedEvent

An event created by Polar when the units on a subscription are changed.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `SubscriptionUnitsUpdatedMetadata` | yes |  |

## SubscriptionUnitsUpdatedMetadata

| Field | Type | Required | Description |
|---|---|---|---|
| `subscription_id` | string | yes |  |
| `old_units` | integer | yes |  |
| `new_units` | integer | yes |  |
| `proration_behavior` | string | yes |  |

## SubscriptionUpdate

Type: anyOf(`SubscriptionUpdateBase`, `SubscriptionUpdateSeats`, `SubscriptionUpdateUnits`, `SubscriptionUpdateBillingPeriod`, `SubscriptionCancel`, `SubscriptionRevoke`, `SubscriptionPause`, `SubscriptionResume`, `SubscriptionUpdateClear`)

## SubscriptionUpdateBase

| Field | Type | Required | Description |
|---|---|---|---|
| `metadata` | object |  | Key-value object allowing you to store additional information. The key must be a string with a maximum length of **40 characters**. The value must be either: * A string with a maximum length of **500 characters** * An integer * A floating-point number * A boolean You can store up to **50 key-value pairs**. |
| `product_id` | anyOf(string (uuid4), null) |  | Update subscription to another product. |
| `proration_behavior` | anyOf(`SubscriptionProrationBehavior`, null) |  | Determine how to handle the proration billing. If not provided, will use the default organization setting. |
| `discount_id` | anyOf(string (uuid4), null) |  | Update the subscription to apply a new discount. If set to `null`, the discount will be removed. The change will be applied on the next billing cycle. |
| `trial_end` | anyOf(anyOf(string (date-time), string), null) |  | Set or extend the trial period of the subscription. If set to `now`, the trial will end immediately and the first billing cycle will be charged synchronously. The subscription remains trialing if the payment fails. |

## SubscriptionUpdateBillingPeriod

| Field | Type | Required | Description |
|---|---|---|---|
| `current_billing_period_end` | string (date-time) | yes | Set a new date for the end of the current billing period. The subscription will renew on this date. The new date can be earlier or later than the current period end, as long as it's in the future. If the subscription is set to cancel at the end of the period, it'll end on this new date instead. It is not possible to update the current billing period on a subscription that's already revoked or not active. |

## SubscriptionUpdateClear

| Field | Type | Required | Description |
|---|---|---|---|
| `pending_update` | null | yes | Clear the pending subscription update. Set to null to remove scheduled changes. |

## SubscriptionUpdateClearedEvent

An event created by Polar when a pending subscription update is cleared without being applied.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `SubscriptionUpdateClearedMetadata` | yes |  |

## SubscriptionUpdateClearedMetadata

| Field | Type | Required | Description |
|---|---|---|---|
| `subscription_id` | string | yes |  |

## SubscriptionUpdateSeats

| Field | Type | Required | Description |
|---|---|---|---|
| `seats` | integer | yes | Update the number of seats for this subscription. |
| `proration_behavior` | anyOf(`SubscriptionProrationBehavior`, null) |  | Determine how to handle the proration billing. If not provided, will use the default organization setting. |

## SubscriptionUpdateUnits

| Field | Type | Required | Description |
|---|---|---|---|
| `units` | integer | yes | Update the number of units for this subscription. |
| `proration_behavior` | anyOf(`SubscriptionProrationBehavior`, null) |  | Determine how to handle the proration billing. If not provided, will use the default organization setting. |

## SubscriptionUpdatedEvent

An event created by Polar when a subscription is updated.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `name` | string | yes | The name of the event. |
| `metadata` | `SubscriptionUpdatedMetadata` | yes |  |

## SubscriptionUpdatedMetadata

| Field | Type | Required | Description |
|---|---|---|---|
| `product_id` | string |  |  |
| `proration_behavior` | `SubscriptionProrationBehavior` |  |  |
| `discount_id` | anyOf(string, null) |  |  |
| `trial_end` | string |  |  |
| `seats` | integer |  |  |
| `units` | integer |  |  |
| `billing_period_end` | string |  |  |
| `subscription_id` | string | yes |  |

## SubscriptionUser

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes |  |
| `email` | anyOf(string, null) |  |  |
| `public_name` | string | yes |  |
| `avatar_url` | anyOf(string, null) |  |  |
| `github_username` | anyOf(string, null) |  |  |

## SupportCaseAttachmentFileCreate

Schema to create a file attached to a support case.

| Field | Type | Required | Description |
|---|---|---|---|
| `organization_id` | anyOf(string (uuid4), null) |  |  |
| `name` | string | yes |  |
| `mime_type` | string | yes | MIME type of the file. Images, videos, PDF, CSV, plain text, Word and Excel documents are supported. |
| `size` | integer | yes | Size of the file. A maximum of 250 MB is allowed for this type of file. |
| `checksum_sha256_base64` | anyOf(string, null) |  |  |
| `upload` | `S3FileCreateMultipart` | yes |  |
| `service` | string | yes |  |
| `version` | anyOf(string, null) |  |  |

## SupportCaseAttachmentFileRead

File attached to a support case (private; fetched via presigned URL).

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `organization_id` | string (uuid4) | yes |  |
| `name` | string | yes |  |
| `path` | string | yes |  |
| `mime_type` | string | yes |  |
| `size` | integer | yes |  |
| `storage_version` | anyOf(string, null) | yes |  |
| `checksum_etag` | anyOf(string, null) | yes |  |
| `checksum_sha256_base64` | anyOf(string, null) | yes |  |
| `checksum_sha256_hex` | anyOf(string, null) | yes |  |
| `last_modified_at` | anyOf(string (date-time), null) | yes |  |
| `version` | anyOf(string, null) | yes |  |
| `service` | string | yes |  |
| `is_uploaded` | boolean | yes |  |
| `created_at` | string (date-time) | yes |  |
| `size_readable` | string | yes |  |

## SystemEvent

Type: oneOf(`MeterCreditEvent`, `MeterResetEvent`, `BenefitGrantedEvent`, `BenefitCycledEvent`, `BenefitUpdatedEvent`, `BenefitRevokedEvent`, `SubscriptionCreatedEvent`, `SubscriptionUpdatedEvent`, `SubscriptionCycledEvent`, `SubscriptionCanceledEvent`, `SubscriptionRevokedEvent`, `SubscriptionPastDueEvent`, `SubscriptionReactivatedEvent`, `SubscriptionReinstatedEvent`, `SubscriptionPausedEvent`, `SubscriptionResumedEvent`, `SubscriptionMigratedEvent`, `SubscriptionUncanceledEvent`, `SubscriptionProductUpdatedEvent`, `SubscriptionSeatsUpdatedEvent`, `SubscriptionUnitsUpdatedEvent`, `SubscriptionBillingPeriodUpdatedEvent`, `SubscriptionUpdateClearedEvent`, `OrderPaidEvent`, `OrderRefundedEvent`, `OrderVoidedEvent`, `OrderUnvoidedEvent`, `CheckoutCreatedEvent`, `CustomerCreatedEvent`, `CustomerUpdatedEvent`, `CustomerDeletedEvent`, `BalanceOrderEvent`, `BalanceCreditOrderEvent`, `BalanceRefundEvent`, `BalanceRefundReversalEvent`, `BalanceDisputeEvent`, `BalanceDisputeReversalEvent`)

## TaxBehavior

Type: string enum: inclusive, exclusive

## TaxBehaviorOption

Type: string enum: location, inclusive, exclusive

## TaxIDFormat

List of supported tax ID formats.

Ref: https://docs.stripe.com/billing/customer/tax-ids#supported-tax-id

Type: string enum: ad_nrt, ae_trn, ar_cuit, au_abn, au_arn, bg_uic, bh_vat, bo_tin, br_cnpj, br_cpf, ca_bn, ca_gst_hst

## Tier

A per-unit rate up to and including `bound`.

Each tier starts where the previous one ended. The first starts at
zero. `bound` is None on the last tier if it's unbounded. Rates are
in cents and may be fractional.

Rates carry no precision bound: this schema reads stored rows, and a
bound tightened later would stop them loading. `TierInput` holds the
rules new rates must meet.

| Field | Type | Required | Description |
|---|---|---|---|
| `bound` | anyOf(integer, null) |  |  |
| `unit_amount` | string | yes |  |

## TierInput

A tier submitted through the API. Rates stop at the reach of the
BigInteger amount columns, with 12 decimal places.

| Field | Type | Required | Description |
|---|---|---|---|
| `bound` | anyOf(integer, null) |  |  |
| `unit_amount` | anyOf(number, string) | yes |  |

## TierType

Type: string enum: volume, graduated

## Tiers

The structure of the shared tiers JSONB column, used by every tiered
price type. Purchasable quantity bounds live in the `minimum_units` and
`maximum_units` columns, not here.

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | `TierType` | yes |  |
| `tiers` | array of `Tier` | yes |  |

## TiersInput

Tiers submitted through the API. Kept apart from `Tiers` so tightening
a rule here never stops a stored row from loading.

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | `TierType` | yes |  |
| `tiers` | array of `TierInput` | yes |  |

## TimeInterval

Type: string enum: year, month, week, day, hour

## TokenResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `access_token` | string | yes |  |
| `token_type` | string | yes |  |
| `expires_in` | integer | yes |  |
| `refresh_token` | anyOf(string, null) |  |  |
| `scope` | string | yes |  |
| `id_token` | anyOf(string, null) |  |  |

## TrialAlreadyRedeemed

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## TrialInterval

Type: string enum: day, week, month, year

## Unauthorized

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## UniqueAggregation

| Field | Type | Required | Description |
|---|---|---|---|
| `func` | string |  |  |
| `property` | string | yes |  |

## UpdateSubscriptionPlanNotAllowed

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## UpdateSubscriptionSeatsNotAllowed

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## UpdateSubscriptionUnitsNotAllowed

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string | yes |  |
| `detail` | string | yes |  |

## UserEvent

An event you created through the ingestion API.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `timestamp` | string (date-time) | yes | The timestamp of the event. |
| `organization_id` | string (uuid4) | yes | The ID of the organization owning the event. |
| `customer_id` | anyOf(string (uuid4), null) | yes | ID of the customer in your Polar organization associated with the event. |
| `customer` | anyOf(`Customer`, null) | yes | The customer associated with the event. |
| `external_customer_id` | anyOf(string, null) | yes | ID of the customer in your system associated with the event. |
| `member_id` | anyOf(string (uuid4), null) |  | ID of the member within the customer's organization who performed the action inside B2B. |
| `external_member_id` | anyOf(string, null) |  | ID of the member in your system within the customer's organization who performed the action inside B2B. |
| `child_count` | integer |  | Number of direct child events linked to this event. |
| `parent_id` | anyOf(string (uuid4), null) |  | The ID of the parent event. |
| `label` | string | yes | Human readable label of the event type. |
| `name` | string | yes | The name of the event. |
| `source` | string | yes | The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API. |
| `metadata` | `EventMetadataOutput` | yes |  |

## UserInfoOrganization

| Field | Type | Required | Description |
|---|---|---|---|
| `sub` | string | yes |  |
| `name` | anyOf(string, null) |  |  |

## UserInfoUser

| Field | Type | Required | Description |
|---|---|---|---|
| `sub` | string | yes |  |
| `name` | anyOf(string, null) |  |  |
| `email` | anyOf(string, null) |  |  |
| `email_verified` | anyOf(boolean, null) |  |  |

## ValidatedLicenseKey

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string (uuid4) | yes | The ID of the object. |
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `organization_id` | string (uuid4) | yes |  |
| `customer_id` | string (uuid4) | yes |  |
| `customer` | `LicenseKeyCustomer` | yes |  |
| `member_id` | anyOf(string (uuid4), null) | yes | The ID of the seat member holding this key, if any. |
| `member` | anyOf(`LicenseKeyMember`, null) | yes | The seat member holding this key. Set for keys granted through a seat-based product; `null` for keys granted to the customer directly. |
| `benefit_id` | string (uuid4) | yes | The benefit ID. |
| `key` | string | yes |  |
| `display_key` | string | yes |  |
| `status` | string | yes |  |
| `limit_activations` | anyOf(integer, null) | yes |  |
| `usage` | integer | yes |  |
| `limit_usage` | anyOf(integer, null) | yes |  |
| `validations` | integer | yes |  |
| `last_validated_at` | anyOf(string (date-time), null) | yes |  |
| `expires_at` | anyOf(string (date-time), null) | yes |  |
| `activation` | anyOf(`LicenseKeyActivationBase`, null) |  |  |

## ValidationError

| Field | Type | Required | Description |
|---|---|---|---|
| `loc` | array of anyOf(string, integer) | yes |  |
| `msg` | string | yes |  |
| `type` | string | yes |  |
| `input` | object |  |  |
| `ctx` | object |  |  |

## Visibility

Type: string enum: draft, private, public

## WebTokenRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `grant_type` | string | yes |  |
| `client_id` | string | yes |  |
| `client_secret` | string | yes |  |
| `session_token` | string | yes |  |
| `sub_type` | string enum: user, organization |  |  |
| `sub` | anyOf(string (uuid4), null) |  |  |
| `scope` | anyOf(string, null) |  |  |

## WebhookBenefitCreatedPayload

Sent when a new benefit is created.

**Discord & Slack support:** Basic

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `Benefit` | yes |  |

## WebhookBenefitGrantCreatedPayload

Sent when a new benefit grant is created.

**Discord & Slack support:** Basic

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `BenefitGrantWebhook` | yes |  |

## WebhookBenefitGrantCycledPayload

Sent when a benefit grant is cycled,
meaning the related subscription has been renewed for another period.

**Discord & Slack support:** Basic

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `BenefitGrantWebhook` | yes |  |

## WebhookBenefitGrantRevokedPayload

Sent when a benefit grant is revoked.

**Discord & Slack support:** Basic

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `BenefitGrantWebhook` | yes |  |

## WebhookBenefitGrantUpdatedPayload

Sent when a benefit grant is updated.

**Discord & Slack support:** Basic

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `BenefitGrantWebhook` | yes |  |

## WebhookBenefitUpdatedPayload

Sent when a benefit is updated.

**Discord & Slack support:** Basic

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `Benefit` | yes |  |

## WebhookCheckoutCreatedPayload

Sent when a new checkout is created.

**Discord & Slack support:** Basic

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `Checkout` | yes |  |

## WebhookCheckoutExpiredPayload

Sent when a checkout expires.

This event fires when a checkout reaches its expiration time without being completed.
Developers can use this to send reminder emails or track checkout abandonment.

**Discord & Slack support:** Basic

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `Checkout` | yes |  |

## WebhookCheckoutUpdatedPayload

Sent when a checkout is updated.

**Discord & Slack support:** Basic

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `Checkout` | yes |  |

## WebhookCustomerCreatedPayload

Sent when a new customer is created.

A customer can be created:

* After a successful checkout.
* Programmatically via the API.

**Discord & Slack support:** Basic

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `Customer` | yes |  |

## WebhookCustomerDeletedPayload

Sent when a customer is deleted.

**Discord & Slack support:** Basic

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `Customer` | yes |  |

## WebhookCustomerSeatAssignedPayload

Sent when a new customer seat is assigned.

This event is triggered when a seat is assigned to a customer by the organization.
The customer will receive an invitation email to claim the seat.

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `CustomerSeat` | yes |  |

## WebhookCustomerSeatClaimedPayload

Sent when a customer seat is claimed.

This event is triggered when a customer accepts the seat invitation and claims their access.

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `CustomerSeat` | yes |  |

## WebhookCustomerSeatRevokedPayload

Sent when a customer seat is revoked.

This event is triggered when access to a seat is revoked, either manually by the organization or automatically when a subscription is canceled.

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `CustomerSeat` | yes |  |

## WebhookCustomerStateChangedPayload

Sent when a customer state has changed.

It's triggered when:

* Customer is created, updated or deleted.
* A subscription is created or updated.
* A benefit is granted or revoked.

**Discord & Slack support:** Basic

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `CustomerState` | yes |  |

## WebhookCustomerUpdatedPayload

Sent when a customer is updated.

This event is fired when the customer details are updated.

If you want to be notified when a customer subscription or benefit state changes, you should listen to the `customer_state_changed` event.

**Discord & Slack support:** Basic

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `Customer` | yes |  |

## WebhookDelivery

A webhook delivery for a webhook event.

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `succeeded` | boolean | yes | Whether the delivery was successful. |
| `http_code` | anyOf(integer, null) | yes | The HTTP code returned by the URL. `null` if the endpoint was unreachable. |
| `response` | anyOf(string, null) | yes | The response body returned by the URL, or the error message if the endpoint was unreachable. |
| `webhook_event` | `WebhookEvent` | yes | The webhook event sent by this delivery. |

## WebhookDiscountCreatedPayload

Sent when a new discount is created.

**Discord & Slack support:** Basic

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `Discount` | yes |  |

## WebhookDiscountDeletedPayload

Sent when a discount is deleted.

**Discord & Slack support:** Basic

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `Discount` | yes |  |

## WebhookDiscountUpdatedPayload

Sent when a discount is updated.

**Discord & Slack support:** Basic

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `Discount` | yes |  |

## WebhookDisputeCreatedPayload

Sent when a dispute is opened on a payment.

**Discord & Slack support:** Basic

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `Dispute` | yes |  |

## WebhookDisputeUpdatedPayload

Sent when the status of a dispute changes.

**Discord & Slack support:** Basic

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `Dispute` | yes |  |

## WebhookEndpoint

A webhook endpoint.

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `url` | string | yes | The URL where the webhook events will be sent. |
| `name` | anyOf(string, null) |  | An optional name for the webhook endpoint to help organize and identify it. |
| `api_version` | string | yes | The API version that'll be used in event payloads. |
| `format` | `WebhookFormat` | yes | The format of the webhook payload. |
| `secret` | string | yes | The secret used to sign the webhook events. |
| `organization_id` | string (uuid4) | yes | The organization ID associated with the webhook endpoint. |
| `events` | array of `WebhookEventType` | yes | The events that will trigger the webhook. |
| `enabled` | boolean | yes | Whether the webhook endpoint is enabled and will receive events. |
| `uses_standard_webhook_signature` | boolean | yes | Whether Polar signs deliveries to this endpoint with Standard Webhooks. False means Polar's original HMAC over the UTF-8 bytes of the full secret. |

## WebhookEndpointCreate

Schema to create a webhook endpoint.

| Field | Type | Required | Description |
|---|---|---|---|
| `url` | string (uri) | yes | The URL where the webhook events will be sent. |
| `name` | anyOf(string, null) |  | An optional name for the webhook endpoint to help organize and identify it. |
| `api_version` | string enum: 2026-04, 2026-10 |  | The API version that'll be used in event payloads. |
| `format` | string enum: raw, discord, slack | yes | The format of the webhook payload. |
| `events` | array of `WebhookEventType` | yes | The events that will trigger the webhook. |
| `organization_id` | anyOf(string (uuid4), null) |  | The organization ID associated with the webhook endpoint. **Required unless you use an organization token.** |

## WebhookEndpointUpdate

Schema to update a webhook endpoint.

| Field | Type | Required | Description |
|---|---|---|---|
| `url` | anyOf(string (uri), null) |  |  |
| `name` | anyOf(string, null) |  | An optional name for the webhook endpoint. Set to `null` to clear it. |
| `api_version` | anyOf(string enum: 2026-04, 2026-10, null) |  | The API version that'll be used in event payloads. |
| `format` | anyOf(string enum: raw, discord, slack, null) |  |  |
| `events` | anyOf(array of `WebhookEventType`, null) |  |  |
| `enabled` | anyOf(boolean, null) |  | Whether the webhook endpoint is enabled. |

## WebhookEvent

A webhook event.

An event represent something that happened in the system
that should be sent to the webhook endpoint.

It can be delivered multiple times until it's marked as succeeded,
each one creating a new delivery.

| Field | Type | Required | Description |
|---|---|---|---|
| `created_at` | string (date-time) | yes | Creation timestamp of the object. |
| `modified_at` | anyOf(string (date-time), null) | yes | Last modification timestamp of the object. |
| `id` | string (uuid4) | yes | The ID of the object. |
| `last_http_code` | anyOf(integer, null) |  | Last HTTP code returned by the URL. `null` if no delviery has been attempted or if the endpoint was unreachable. |
| `succeeded` | anyOf(boolean, null) |  | Whether this event was successfully delivered. `null` if no delivery has been attempted. |
| `skipped` | boolean | yes | Whether this event was skipped because the webhook endpoint was disabled. |
| `api_version` | string | yes | The API version used in the payload of this event. |
| `payload` | anyOf(string, null) | yes | The payload of the webhook event. |
| `type` | `WebhookEventType` | yes | The type of the webhook event. |
| `is_archived` | boolean | yes | Whether this event is archived. Archived events can't be redelivered, and the payload is not accessible anymore. |

## WebhookEventType

Type: string enum: checkout.created, checkout.updated, checkout.expired, customer.created, customer.updated, customer.deleted, customer.state_changed, customer_seat.assigned, customer_seat.claimed, customer_seat.revoked, member.created, member.updated

## WebhookFormat

Type: string enum: raw, discord, slack, mcp

## WebhookMemberCreatedPayload

Sent when a new member is created.

A member represents an individual within a customer (team).
This event is triggered when a member is added to a customer,
either programmatically via the API or when an owner is automatically
created for a new customer.

**Discord & Slack support:** Basic

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `Member` | yes |  |

## WebhookMemberDeletedPayload

Sent when a member is deleted.

This event is triggered when a member is removed from a customer.
Any active seats assigned to the member will be automatically revoked.

**Discord & Slack support:** Basic

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `Member` | yes |  |

## WebhookMemberUpdatedPayload

Sent when a member is updated.

This event is triggered when member details are updated,
such as their name or role within the customer.

**Discord & Slack support:** Basic

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `Member` | yes |  |

## WebhookOrderCreatedPayload

Sent when a new order is created.

A new order is created when:

* A customer purchases a one-time product. In this case, `billing_reason` is set to `purchase`.
* A customer starts a subscription. In this case, `billing_reason` is set to `subscription_create`.
* A subscription is renewed. In this case, `billing_reason` is set to `subscription_cycle`.
* A subscription is upgraded or downgraded with an immediate proration invoice. In this case, `billing_reason` is set to `subscription_update`.

> [!WARNING]
> The order might not be paid yet, so the `status` field might be `pending`.

**Discord & Slack support:** Full

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `Order` | yes |  |

## WebhookOrderPaidPayload

Sent when an order is paid.

When you receive this event, the order is fully processed and payment has been received.

**Discord & Slack support:** Full

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `Order` | yes |  |

## WebhookOrderRefundedPayload

Sent when an order is fully or partially refunded.

**Discord & Slack support:** Full

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `Order` | yes |  |

## WebhookOrderUpdatedPayload

Sent when an order is updated.

An order is updated when:

* Its status changes, e.g. from `pending` to `paid`.
* It's refunded, partially or fully.

**Discord & Slack support:** Full

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `Order` | yes |  |

## WebhookOrganizationUpdatedPayload

Sent when a organization is updated.

**Discord & Slack support:** Basic

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `Organization` | yes |  |

## WebhookProductCreatedPayload

Sent when a new product is created.

**Discord & Slack support:** Basic

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `Product` | yes |  |

## WebhookProductUpdatedPayload

Sent when a product is updated.

**Discord & Slack support:** Basic

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `Product` | yes |  |

## WebhookRefundCreatedPayload

Sent when a refund is created regardless of status.

**Discord & Slack support:** Full

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `Refund` | yes |  |

## WebhookRefundUpdatedPayload

Sent when a refund is updated.

**Discord & Slack support:** Full

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `Refund` | yes |  |

## WebhookSubscriptionActivePayload

Sent when a subscription becomes active,
whether because it's a new paid subscription or because payment was recovered.

**Discord & Slack support:** Full

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `Subscription` | yes |  |

## WebhookSubscriptionCanceledPayload

Sent when a subscription is canceled.
Customers might still have access until the end of the current period.

**Discord & Slack support:** Full

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `Subscription` | yes |  |

## WebhookSubscriptionCreatedPayload

Sent when a new subscription is created.

The subscription `status` is `active`, or `trialing` if it starts with a trial.

**Discord & Slack support:** Full

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `Subscription` | yes |  |

## WebhookSubscriptionCycledPayload

Sent when a subscription enters a new billing period.

The payload carries the new `current_period_start` and `current_period_end`.
It fires when the period rolls over, before the renewal order exists and
regardless of whether the renewal payment succeeds — listen to `order.paid`
if you need the payment.

A trial converting to a paid subscription starts a new period, so it fires
there too. Read `status` to tell the two apart.

**Discord & Slack support:** Basic

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `Subscription` | yes |  |

## WebhookSubscriptionMigratedPayload

Sent when Polar takes over billing of a subscription migrated from another provider.

This fires at cutover, once the subscription is live on Polar. `provider`
and `provider_subscription_id` identify the subscription on the billing
provider so you can correlate the two.

**Discord & Slack support:** Basic

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `Subscription` | yes |  |
| `provider` | string | yes | The billing provider the subscription was migrated from. |
| `provider_subscription_id` | string | yes | The identifier of the subscription on the billing provider. |

## WebhookSubscriptionPastDuePayload

Sent when a subscription payment fails and the subscription enters `past_due` status.

This is a recoverable state - the customer can update their payment method to restore the subscription.
Benefits may be revoked depending on the organization's grace period settings.

If payment retries are exhausted, a `subscription.revoked` event will be sent.

**Discord & Slack support:** Full

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `Subscription` | yes |  |

## WebhookSubscriptionPausedPayload

Sent when a subscription is paused and the customer temporarily loses access.

No order is created while paused. The subscription resumes either on its
scheduled resume date or when resumed manually, starting a new billing period.

**Discord & Slack support:** Full

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `Subscription` | yes |  |

## WebhookSubscriptionResumedPayload

Sent when a paused subscription resumes, restoring the customer's access.

Resuming starts a new billing period and charges the customer immediately.

**Discord & Slack support:** Full

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `Subscription` | yes |  |

## WebhookSubscriptionRevokedPayload

Sent when a subscription is revoked and the user loses access immediately.
Happens when the subscription is canceled or payment retries are exhausted (status becomes `unpaid`).

For payment failures that can still be recovered, see `subscription.past_due`.

**Discord & Slack support:** Full

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `Subscription` | yes |  |

## WebhookSubscriptionUncanceledPayload

Sent when a customer revokes a pending cancellation.

When a customer cancels with "at period end", they retain access until the
subscription would renew. During this time, they can change their mind and
undo the cancellation. This event is triggered when they do so.

**Discord & Slack support:** Full

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `Subscription` | yes |  |

## WebhookSubscriptionUpdatedPayload

Sent when a subscription is updated. This event fires for all changes to the subscription, including renewals.

If you want more specific events, you can listen to `subscription.active`, `subscription.canceled`, `subscription.past_due`, and `subscription.revoked`.

To listen specifically for renewals, listen to `subscription.cycled`.

**Discord & Slack support:** On cancellation, past due, and revocation. Renewals are skipped.

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `timestamp` | string (date-time) | yes |  |
| `api_version` | string | yes |  |
| `data` | `Subscription` | yes |  |

