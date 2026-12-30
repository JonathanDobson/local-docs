# Polar API 2026-10 — customer_portal

## GET /v1/customer-portal/benefit-grants/

operationId: `customer_portal:benefit-grants:list`

List Benefit Grants

List benefits grants of the authenticated customer.

**Scopes**: `customer_portal:read` `customer_portal:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `query` | query | anyOf(string, null) |  | Filter by benefit description. |
| `type` | query | anyOf(`BenefitType`, array of `BenefitType`, null) |  | Filter by benefit type. |
| `benefit_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by benefit ID. |
| `checkout_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by checkout ID. |
| `order_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by order ID. |
| `subscription_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by subscription ID. |
| `member_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by member ID. |
| `page` | query | integer |  | Page number, defaults to 1. |
| `limit` | query | integer |  | Size of a page, defaults to 10. Maximum is 100. |
| `sorting` | query | anyOf(array of `CustomerBenefitGrantSortProperty`, null) |  | Sorting criterion. Several criteria can be used simultaneously and will be applied in order. Add a minus sign `-` before the criteria name to sort by descending order. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `ListResource_CustomerBenefitGrant_` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/customer-portal/benefit-grants/{id}

operationId: `customer_portal:benefit-grants:get`

Get Benefit Grant

Get a benefit grant by ID for the authenticated customer.

**Scopes**: `customer_portal:read` `customer_portal:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The benefit grant ID. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `CustomerBenefitGrant` |
| 404 | Benefit grant not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## PATCH /v1/customer-portal/benefit-grants/{id}

operationId: `customer_portal:benefit-grants:update`

Update Benefit Grant

Update a benefit grant for the authenticated customer.

**Scopes**: `customer_portal:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The benefit grant ID. |

Request body (application/json): `CustomerBenefitGrantUpdate`

| Response | Description | Body |
|---|---|---|
| 200 | Benefit grant updated. | `CustomerBenefitGrant` |
| 403 | The benefit grant is revoked and cannot be updated. | `NotPermitted` |
| 404 | Benefit grant not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/customer-portal/customers/me

operationId: `customer_portal:customers:get`

Get Customer

Get authenticated customer.

**Scopes**: `customer_portal:read` `customer_portal:write`

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `CustomerPortalCustomer` |

## PATCH /v1/customer-portal/customers/me

operationId: `customer_portal:customers:update`

Update Customer

Update authenticated customer.

Request body (application/json): `CustomerPortalCustomerUpdate`

| Response | Description | Body |
|---|---|---|
| 200 | Customer updated. | `CustomerPortalCustomer` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/customer-portal/customers/me/payment-methods

operationId: `customer_portal:customers:list_payment_methods`

List Customer Payment Methods

Get saved payment methods of the authenticated customer.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `page` | query | integer |  | Page number, defaults to 1. |
| `limit` | query | integer |  | Size of a page, defaults to 10. Maximum is 100. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `ListResource_CustomerPaymentMethod_` |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/customer-portal/customers/me/payment-methods

operationId: `customer_portal:customers:add_payment_method`

Add Customer Payment Method

Add a payment method to the authenticated customer.

Request body (application/json): `CustomerPaymentMethodCreate`

| Response | Description | Body |
|---|---|---|
| 201 | Payment method created or setup initiated. | `CustomerPaymentMethodCreateResponse` |
| 400 | The card was declined while setting up the payment method. | `PaymentMethodSetupFailed` |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/customer-portal/customers/me/payment-methods/confirm

operationId: `customer_portal:customers:confirm_payment_method`

Confirm Customer Payment Method

Confirm a payment method for the authenticated customer.

Request body (application/json): `CustomerPaymentMethodConfirm`

| Response | Description | Body |
|---|---|---|
| 201 | Payment method created or setup initiated. | `CustomerPaymentMethodCreateResponse` |
| 403 | Customer is not ready to confirm a payment method. | `CustomerNotReady` |
| 422 | Validation Error | `HTTPValidationError` |

## DELETE /v1/customer-portal/customers/me/payment-methods/{id}

operationId: `customer_portal:customers:delete_payment_method`

Delete Customer Payment Method

Delete a payment method from the authenticated customer.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes |  |

| Response | Description | Body |
|---|---|---|
| 204 | Payment method deleted. |  |
| 400 | Payment method is still needed to bill a subscription. | `PaymentMethodInUseByActiveSubscription` |
| 404 | Payment method not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/customer-portal/customers/me/email-update/request

operationId: `customer_portal:customers:request_email_update`

Request Email Change

Request an email change for the authenticated customer.

Request body (application/json): `CustomerEmailUpdateRequest`

| Response | Description | Body |
|---|---|---|
| 202 | Verification email sent. |  |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/customer-portal/customers/me/email-update/check

operationId: `customer_portal:customers:check_email_update`

Check Email Change Token

Check if an email change verification token is still valid.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `token` | query | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 204 | Token is valid. |  |
| 401 | Invalid or expired verification token. |  |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/customer-portal/customers/me/email-update/verify

operationId: `customer_portal:customers:verify_email_update`

Verify Email Change

Verify an email change using the token from the verification email.

Request body (application/json): `CustomerEmailUpdateVerifyRequest`

| Response | Description | Body |
|---|---|---|
| 200 | Email updated successfully. Returns a new session token. | `CustomerEmailUpdateVerifyResponse` |
| 401 | Invalid or expired verification token. |  |
| 422 | Email address is already in use. |  |

## GET /v1/customer-portal/meters/

operationId: `customer_portal:customer_meters:list`

List Meters

List meters of the authenticated customer.

**Scopes**: `customer_portal:read` `customer_portal:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `meter_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by meter ID. |
| `query` | query | anyOf(string, null) |  | Filter by meter name. |
| `page` | query | integer |  | Page number, defaults to 1. |
| `limit` | query | integer |  | Size of a page, defaults to 10. Maximum is 100. |
| `sorting` | query | anyOf(array of `CustomerCustomerMeterSortProperty`, null) |  | Sorting criterion. Several criteria can be used simultaneously and will be applied in order. Add a minus sign `-` before the criteria name to sort by descending order. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `ListResource_CustomerCustomerMeter_` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/customer-portal/meters/{id}

operationId: `customer_portal:customer_meters:get`

Get Customer Meter

Get a meter by ID for the authenticated customer.

**Scopes**: `customer_portal:read` `customer_portal:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The customer meter ID. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `CustomerCustomerMeter` |
| 404 | Customer meter not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/customer-portal/seats

operationId: `customer_portal:seats:list_seats`

List Seats

**Scopes**: `customer_portal:read` `customer_portal:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `subscription_id` | query | anyOf(string (uuid4), null) |  | Subscription ID |
| `order_id` | query | anyOf(string (uuid4), null) |  | Order ID |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `SeatsList` |
| 401 | Authentication required |  |
| 403 | Not permitted |  |
| 404 | Subscription or order not found |  |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/customer-portal/seats

operationId: `customer_portal:seats:assign_seat`

Assign Seat

Request body (application/json): `CustomerSeatAssign`

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `CustomerSeat` |
| 400 | No available seats or customer already has a seat |  |
| 401 | Authentication required |  |
| 403 | Not permitted |  |
| 404 | Subscription, order, or customer not found |  |
| 422 | Validation Error | `HTTPValidationError` |

## DELETE /v1/customer-portal/seats/{seat_id}

operationId: `customer_portal:seats:revoke_seat`

Revoke Seat

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `seat_id` | path | string (uuid4) | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `CustomerSeat` |
| 401 | Authentication required |  |
| 403 | Not permitted |  |
| 404 | Seat not found |  |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/customer-portal/seats/{seat_id}/resend

operationId: `customer_portal:seats:resend_invitation`

Resend Invitation

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `seat_id` | path | string (uuid4) | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `CustomerSeat` |
| 400 | Seat is not pending or already claimed |  |
| 401 | Authentication required |  |
| 403 | Not permitted |  |
| 404 | Seat not found |  |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/customer-portal/seats/subscriptions

operationId: `customer_portal:seats:list_claimed_subscriptions`

List Claimed Subscriptions

List all subscriptions where the authenticated customer has claimed a seat.

**Scopes**: `customer_portal:read` `customer_portal:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `page` | query | integer |  | Page number, defaults to 1. |
| `limit` | query | integer |  | Size of a page, defaults to 10. Maximum is 100. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `ListResource_CustomerSubscription_` |
| 401 | Authentication required |  |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/customer-portal/customer-session/introspect

operationId: `customer_portal:customer-session:introspect`

Introspect Customer Session

Introspect the current session and return its information.

**Scopes**: `customer_portal:read` `customer_portal:write`

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `CustomerCustomerSession` |

## GET /v1/customer-portal/customer-session/user

operationId: `customer_portal:customer-session:get_authenticated_user`

Get Authenticated Portal User

Get information about the currently authenticated portal user.

**Scopes**: `customer_portal:read` `customer_portal:write`

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `PortalAuthenticatedUser` |

## GET /v1/customer-portal/downloadables/

operationId: `customer_portal:downloadables:list`

List Downloadables

**Scopes**: `customer_portal:read` `customer_portal:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `benefit_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by benefit ID. |
| `page` | query | integer |  | Page number, defaults to 1. |
| `limit` | query | integer |  | Size of a page, defaults to 10. Maximum is 100. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `ListResource_DownloadableRead_` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/customer-portal/license-keys/

operationId: `customer_portal:license_keys:list`

List License Keys

**Scopes**: `customer_portal:read` `customer_portal:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `benefit_id` | query | anyOf(string (uuid4), null) |  | Filter by a specific benefit |
| `page` | query | integer |  | Page number, defaults to 1. |
| `limit` | query | integer |  | Size of a page, defaults to 10. Maximum is 100. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `ListResource_LicenseKeyRead_` |
| 401 | Not authorized to manage license key. | `Unauthorized` |
| 404 | License key not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/customer-portal/license-keys/{id}

operationId: `customer_portal:license_keys:get`

Get License Key

Get a license key.

**Scopes**: `customer_portal:read` `customer_portal:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `LicenseKeyWithActivations` |
| 404 | License key not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/customer-portal/license-keys/{id}/rotate

operationId: `customer_portal:license_keys:rotate`

Rotate License Key

Rotate a license key.

Generates a new key string for the same license key record. The previous
key string immediately stops validating. Status, usage, limits, expiry,
and activations are preserved.

**Scopes**: `customer_portal:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `RotatedLicenseKey` |
| 400 | License key cannot be rotated in its current status. Allowed statuses: disabled, granted. | `RotateNotPermitted` |
| 401 | Not authorized to manage license key. | `Unauthorized` |
| 404 | License key not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/customer-portal/license-keys/validate

operationId: `customer_portal:license_keys:validate`

Validate License Key

Validate a license key.

> This endpoint doesn't require authentication and can be safely used on a public
> client, like a desktop application or a mobile app.
> If you plan to validate a license key on a server, use the `/v1/license-keys/validate`
> endpoint instead.

Request body (application/json): `LicenseKeyValidate`

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `ValidatedLicenseKey` |
| 400 | The requested usage increment exceeds the license key's remaining usage allowance. | `BadRequest` |
| 404 | License key not found, revoked, disabled, or expired, or the supplied activation is missing or does not match, or the conditions, benefit, or customer do not match. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/customer-portal/license-keys/activate

operationId: `customer_portal:license_keys:activate`

Activate License Key

Activate a license key instance.

> This endpoint doesn't require authentication and can be safely used on a public
> client, like a desktop application or a mobile app.
> If you plan to validate a license key on a server, use the `/v1/license-keys/activate`
> endpoint instead.

Request body (application/json): `LicenseKeyActivate`

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `LicenseKeyActivationCreated` |
| 403 | License key is revoked, disabled, or expired, does not support activations, or has reached its activation limit. Use /validate for licenses without activations. | `NotPermitted` |
| 404 | License key not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/customer-portal/license-keys/deactivate

operationId: `customer_portal:license_keys:deactivate`

Deactivate License Key

Deactivate a license key instance.

> This endpoint doesn't require authentication and can be safely used on a public
> client, like a desktop application or a mobile app.
> If you plan to validate a license key on a server, use the `/v1/license-keys/deactivate`
> endpoint instead.

Request body (application/json): `LicenseKeyDeactivate`

| Response | Description | Body |
|---|---|---|
| 204 | License key activation deactivated. |  |
| 404 | License key or activation not found, or activation does not belong to the license key. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/customer-portal/members

operationId: `customer_portal:members:list_members`

List Members

List all members of the customer's team.

Only available to owners and billing managers of team customers.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `page` | query | integer |  | Page number, defaults to 1. |
| `limit` | query | integer |  | Size of a page, defaults to 10. Maximum is 100. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `ListResource_CustomerPortalMember_` |
| 401 | Authentication required |  |
| 403 | Not permitted - requires owner or billing manager role |  |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/customer-portal/members

operationId: `customer_portal:members:add_member`

Add Member

Add a new member to the customer's team.

Only available to owners and billing managers of team customers.

Rules:
- Cannot add a member with the owner role (there must be exactly one owner)
- If a member with this email already exists, the existing member is returned

Request body (application/json): `CustomerPortalMemberCreate`

| Response | Description | Body |
|---|---|---|
| 201 | Member added. | `CustomerPortalMember` |
| 400 | Invalid request or member already exists. |  |
| 401 | Authentication required |  |
| 403 | Not permitted - requires owner or billing manager role |  |
| 422 | Validation Error | `HTTPValidationError` |

## PATCH /v1/customer-portal/members/{id}

operationId: `customer_portal:members:update_member`

Update Member

Update a member's name or role.

Only available to owners and billing managers of team customers.

Rules:
- Cannot modify your own role (to prevent self-demotion)
- Customer must have exactly one owner at all times

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid) | yes |  |

Request body (application/json): `CustomerPortalMemberUpdate`

| Response | Description | Body |
|---|---|---|
| 200 | Member updated. | `CustomerPortalMember` |
| 400 | Invalid role change. |  |
| 401 | Authentication required |  |
| 403 | Not permitted - requires owner or billing manager role |  |
| 404 | Member not found. |  |
| 422 | Validation Error | `HTTPValidationError` |

## DELETE /v1/customer-portal/members/{id}

operationId: `customer_portal:members:remove_member`

Remove Member

Remove a member from the team.

Only available to owners and billing managers of team customers.

Rules:
- Cannot remove yourself
- Cannot remove the only owner

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid) | yes |  |

| Response | Description | Body |
|---|---|---|
| 204 | Member removed. |  |
| 400 | Cannot remove the only owner. |  |
| 401 | Authentication required |  |
| 403 | Not permitted - requires owner or billing manager role |  |
| 404 | Member not found. |  |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/customer-portal/orders/

operationId: `customer_portal:orders:list`

List Orders

List orders of the authenticated customer.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `product_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by product ID. |
| `product_billing_type` | query | anyOf(`ProductBillingType`, array of `ProductBillingType`, null) |  | Filter by product billing type. `recurring` will filter data corresponding to subscriptions creations or renewals. `one_time` will filter data corresponding to one-time purchases. |
| `subscription_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by subscription ID. |
| `query` | query | anyOf(string, null) |  | Search by product or organization name. |
| `page` | query | integer |  | Page number, defaults to 1. |
| `limit` | query | integer |  | Size of a page, defaults to 10. Maximum is 100. |
| `sorting` | query | anyOf(array of `CustomerOrderSortProperty`, null) |  | Sorting criterion. Several criteria can be used simultaneously and will be applied in order. Add a minus sign `-` before the criteria name to sort by descending order. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `ListResource_CustomerOrder_` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/customer-portal/orders/{id}

operationId: `customer_portal:orders:get`

Get Order

Get an order by ID for the authenticated customer.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The order ID. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `CustomerOrder` |
| 404 | Order not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## PATCH /v1/customer-portal/orders/{id}

operationId: `customer_portal:orders:update`

Update Order

Update an order for the authenticated customer.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The order ID. |

Request body (application/json): `CustomerOrderUpdate`

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `CustomerOrder` |
| 404 | Order not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/customer-portal/orders/{id}/invoice

operationId: `customer_portal:orders:invoice`

Get Order Invoice

Get an order's invoice data.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The order ID. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `CustomerOrderInvoice` |
| 404 | Order not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/customer-portal/orders/{id}/invoice

operationId: `customer_portal:orders:generate_invoice`

Generate Order Invoice

Trigger generation of an order's invoice.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The order ID. |

| Response | Description | Body |
|---|---|---|
| 202 | Successful Response |  |
| 404 | Order not found. | `ResourceNotFound` |
| 409 | Order is not eligible for invoice generation (invalid status). | `OrderNotEligibleForInvoice` |
| 422 | Order is missing billing name or address. | `MissingInvoiceBillingDetails` |

## GET /v1/customer-portal/orders/{id}/receipt

operationId: `customer_portal:orders:receipt`

Get Order Receipt

Get a presigned URL to download an order's receipt PDF.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The order ID. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `CustomerOrderReceipt` |
| 202 | Receipt generation in progress. |  |
| 404 | Order not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/customer-portal/organizations/{slug}

operationId: `customer_portal:organizations:get`

Get Organization

Get a customer portal's organization by slug.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `slug` | path | string | yes | The organization slug. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `CustomerOrganizationData` |
| 404 | Organization not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/customer-portal/subscriptions/

operationId: `customer_portal:subscriptions:list`

List Subscriptions

List subscriptions of the authenticated customer.

**Scopes**: `customer_portal:read` `customer_portal:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `product_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by product ID. |
| `active` | query | anyOf(boolean, null) |  | Filter by active or cancelled subscription. |
| `query` | query | anyOf(string, null) |  | Search by product or organization name. |
| `page` | query | integer |  | Page number, defaults to 1. |
| `limit` | query | integer |  | Size of a page, defaults to 10. Maximum is 100. |
| `sorting` | query | anyOf(array of `CustomerSubscriptionSortProperty`, null) |  | Sorting criterion. Several criteria can be used simultaneously and will be applied in order. Add a minus sign `-` before the criteria name to sort by descending order. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `ListResource_CustomerSubscription_` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/customer-portal/subscriptions/{id}

operationId: `customer_portal:subscriptions:get`

Get Subscription

Get a subscription for the authenticated customer.

**Scopes**: `customer_portal:read` `customer_portal:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The subscription ID. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `CustomerSubscription` |
| 404 | Customer subscription was not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## PATCH /v1/customer-portal/subscriptions/{id}

operationId: `customer_portal:subscriptions:update`

Update Subscription

Update a subscription of the authenticated customer.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The subscription ID. |

Request body (application/json): `CustomerSubscriptionUpdate`

| Response | Description | Body |
|---|---|---|
| 200 | Customer subscription updated. | `CustomerSubscription` |
| 402 | Payment required to apply the subscription update. | `PaymentFailed` |
| 403 | Customer subscription is already canceled or will be at the end of the period, the user lacks billing permissions, or pausing/resuming is not enabled for the organization. | anyOf(`AlreadyCanceledSubscription`, `PauseResumeNotAllowed`, `UpdateSubscriptionPlanNotAllowed`, `UpdateSubscriptionSeatsNotAllowed`, `UpdateSubscriptionUnitsNotAllowed`) |
| 404 | Customer subscription was not found. | `ResourceNotFound` |
| 409 | The subscription has no payment method to charge, or is not scheduled to be canceled. | anyOf(`PaymentMethodRequired`, `SubscriptionNotScheduledToCancel`) |
| 422 | Validation Error | `HTTPValidationError` |

## DELETE /v1/customer-portal/subscriptions/{id}

operationId: `customer_portal:subscriptions:cancel`

Cancel Subscription

Cancel a subscription of the authenticated customer.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The subscription ID. |

| Response | Description | Body |
|---|---|---|
| 200 | Customer subscription is canceled. | `CustomerSubscription` |
| 403 | Customer subscription is already canceled or will be at the end of the period, or the user lacks billing permissions. | `AlreadyCanceledSubscription` |
| 404 | Customer subscription was not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |
