# Polar API 2026-10 — customers

## GET /v1/customers/

operationId: `customers:list`

List Customers

List customers.

**Scopes**: `customers:read` `customers:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by organization ID. |
| `email` | query | anyOf(string, null) |  | Filter by exact email. |
| `query` | query | anyOf(string, null) |  | Filter by name, email, or external ID. |
| `active` | query | anyOf(boolean, null) |  | Filter by active customers, i.e. customers with at least one trialing, active or past_due subscription. |
| `page` | query | integer |  | Page number, defaults to 1. |
| `limit` | query | integer |  | Size of a page, defaults to 10. Maximum is 100. |
| `sorting` | query | anyOf(array of `CustomerSortProperty`, null) |  | Sorting criterion. Several criteria can be used simultaneously and will be applied in order. Add a minus sign `-` before the criteria name to sort by descending order. |
| `metadata` | query | `MetadataQuery` |  | Filter by metadata key-value pairs. It uses the `deepObject` style, e.g. `?metadata[key]=value`. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `ListResource_Customer_` |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/customers/

operationId: `customers:create`

Create Customer

Create a customer.

Set `external_id` to the customer's ID in your system to look it up by that ID.

**Scopes**: `customers:write`

Request body (application/json): `CustomerCreate`

| Response | Description | Body |
|---|---|---|
| 201 | Customer created. | `Customer` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/customers/{id}

operationId: `customers:get`

Get Customer

Get a customer by ID.

**Scopes**: `customers:read` `customers:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The customer ID. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `Customer` |
| 404 | Customer not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## PATCH /v1/customers/{id}

operationId: `customers:update`

Update Customer

Update a customer.

**Scopes**: `customers:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The customer ID. |

Request body (application/json): `CustomerUpdate`

| Response | Description | Body |
|---|---|---|
| 200 | Customer updated. | `Customer` |
| 404 | Customer not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## DELETE /v1/customers/{id}

operationId: `customers:delete`

Delete Customer

Delete a customer.

This action cannot be undone and will immediately:
- Cancel any active subscriptions for the customer
- Revoke all their benefits
- Clear any `external_id`

Use it only in the context of deleting a user within your
own service. Otherwise, use more granular API endpoints to cancel
a specific subscription or revoke certain benefits.

Note: The customers information will nonetheless be retained for historic
orders and subscriptions.

Set `anonymize=true` to also anonymize PII for GDPR compliance.

**Scopes**: `customers:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The customer ID. |
| `anonymize` | query | boolean |  | If true, also anonymize the customer's personal data for GDPR compliance. This replaces email with a hashed version, hashes name and billing name (name preserved for businesses with tax_id), clears billing address, and removes OAuth account data. The customer's member records are anonymized too. |

| Response | Description | Body |
|---|---|---|
| 204 | Customer deleted. |  |
| 404 | Customer not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/customers/external/{external_id}

operationId: `customers:get_external`

Get Customer by External ID

Get a customer by external ID.

**Scopes**: `customers:read` `customers:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `external_id` | path | string | yes | The customer external ID. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `Customer` |
| 404 | Customer not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## PATCH /v1/customers/external/{external_id}

operationId: `customers:update_external`

Update Customer by External ID

Update a customer by external ID.

**Scopes**: `customers:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `external_id` | path | string | yes | The customer external ID. |

Request body (application/json): `CustomerUpdateExternalID`

| Response | Description | Body |
|---|---|---|
| 200 | Customer updated. | `Customer` |
| 404 | Customer not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## DELETE /v1/customers/external/{external_id}

operationId: `customers:delete_external`

Delete Customer by External ID

Delete a customer by external ID.

Immediately cancels any active subscriptions and revokes any active benefits.

Set `anonymize=true` to also anonymize PII for GDPR compliance.

**Scopes**: `customers:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `external_id` | path | string | yes | The customer external ID. |
| `anonymize` | query | boolean |  | If true, also anonymize the customer's personal data for GDPR compliance. The customer's member records are anonymized too. |

| Response | Description | Body |
|---|---|---|
| 204 | Customer deleted. |  |
| 404 | Customer not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/customers/{id}/state

operationId: `customers:get_state`

Get Customer State

Get a customer state by ID.

The customer state includes information about
the customer's active subscriptions and benefits.

It's the ideal endpoint to use when you need to get a full overview
of a customer's status.

**Scopes**: `customers:read` `customers:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The customer ID. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `CustomerState` |
| 404 | Customer not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/customers/external/{external_id}/state

operationId: `customers:get_state_external`

Get Customer State by External ID

Get a customer state by external ID.

The customer state includes information about
the customer's active subscriptions and benefits.

It's the ideal endpoint to use when you need to get a full overview
of a customer's status.

**Scopes**: `customers:read` `customers:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `external_id` | path | string | yes | The customer external ID. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `CustomerState` |
| 404 | Customer not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/customers/{id}/payment-methods

operationId: `customers:list_payment_methods`

List Customer Payment Methods

Get saved payment methods of a customer.

**Scopes**: `customers:read` `customers:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The customer ID. |
| `page` | query | integer |  | Page number, defaults to 1. |
| `limit` | query | integer |  | Size of a page, defaults to 10. Maximum is 100. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `ListResource_PaymentMethod_` |
| 404 | Customer not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/customers/external/{external_id}/payment-methods

operationId: `customers:list_payment_methods_external`

List Customer Payment Methods by External ID

Get saved payment methods of a customer by external ID.

**Scopes**: `customers:read` `customers:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `external_id` | path | string | yes | The customer external ID. |
| `page` | query | integer |  | Page number, defaults to 1. |
| `limit` | query | integer |  | Size of a page, defaults to 10. Maximum is 100. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `ListResource_PaymentMethod_` |
| 404 | Customer not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/customers/{id}/members

operationId: `customers:members:list`

List Members

List the members of a customer.

**Scopes**: `members:read` `members:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The customer ID. |
| `role` | query | anyOf(`MemberRole`, null) |  | Filter by member role. |
| `page` | query | integer |  | Page number, defaults to 1. |
| `limit` | query | integer |  | Size of a page, defaults to 10. Maximum is 100. |
| `sorting` | query | anyOf(array of `MemberSortProperty`, null) |  | Sorting criterion. Several criteria can be used simultaneously and will be applied in order. Add a minus sign `-` before the criteria name to sort by descending order. |

| Response | Description | Body |
|---|---|---|
| 200 | Members retrieved. | `ListResource_Member_` |
| 404 | Customer not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/customers/{id}/members

operationId: `customers:members:create`

Create Member

Create a new member for a customer.

Only B2B customers with the member management feature enabled can add members.
The authenticated user or organization must have access to the customer's organization.

**Scopes**: `members:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The customer ID. |

Request body (application/json): `MemberCreateFromCustomer`

| Response | Description | Body |
|---|---|---|
| 201 | Member created. | `Member` |
| 403 | Not permitted to add members. | `NotPermitted` |
| 404 | Customer not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/customers/external/{external_id}/members

operationId: `customers:members:list_external`

List Members by Customer External ID

List the members of a customer identified by its external ID.

**Scopes**: `members:read` `members:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `external_id` | path | string | yes | The customer external ID. |
| `role` | query | anyOf(`MemberRole`, null) |  | Filter by member role. |
| `page` | query | integer |  | Page number, defaults to 1. |
| `limit` | query | integer |  | Size of a page, defaults to 10. Maximum is 100. |
| `sorting` | query | anyOf(array of `MemberSortProperty`, null) |  | Sorting criterion. Several criteria can be used simultaneously and will be applied in order. Add a minus sign `-` before the criteria name to sort by descending order. |

| Response | Description | Body |
|---|---|---|
| 200 | Members retrieved. | `ListResource_Member_` |
| 404 | Customer not found. | `ResourceNotFound` |
| 409 | The external customer ID matches customers in several accessible organizations. | `AmbiguousExternalCustomerID` |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/customers/external/{external_id}/members

operationId: `customers:members:create_external`

Create Member by Customer External ID

Create a new member for a customer identified by its external ID.

**Scopes**: `members:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `external_id` | path | string | yes | The customer external ID. |

Request body (application/json): `MemberCreateFromCustomer`

| Response | Description | Body |
|---|---|---|
| 201 | Member created. | `Member` |
| 403 | Not permitted to add members. | `NotPermitted` |
| 404 | Customer not found. | `ResourceNotFound` |
| 409 | The external customer ID matches customers in several accessible organizations. | `AmbiguousExternalCustomerID` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/customers/{id}/members/{member_id}

operationId: `customers:members:get`

Get Member

Get a member of a customer by its ID.

**Scopes**: `members:read` `members:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The customer ID. |
| `member_id` | path | string (uuid) | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Member retrieved. | `Member` |
| 404 | Member not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## PATCH /v1/customers/{id}/members/{member_id}

operationId: `customers:members:update`

Update Member

Update a member of a customer.

Only name, email and role can be updated.

**Scopes**: `members:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The customer ID. |
| `member_id` | path | string (uuid) | yes |  |

Request body (application/json): `MemberUpdate`

| Response | Description | Body |
|---|---|---|
| 200 | Member updated. | `Member` |
| 404 | Member not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## DELETE /v1/customers/{id}/members/{member_id}

operationId: `customers:members:delete`

Delete Member

Delete a member of a customer.

**Scopes**: `members:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The customer ID. |
| `member_id` | path | string (uuid) | yes |  |

| Response | Description | Body |
|---|---|---|
| 204 | Member deleted. |  |
| 404 | Member not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/customers/external/{external_id}/members/{member_external_id}

operationId: `customers:members:get_external`

Get Member by External ID

Get a member by external ID for a customer identified by its external ID.

**Scopes**: `members:read` `members:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `external_id` | path | string | yes | The customer external ID. |
| `member_external_id` | path | string | yes | The member external ID. |

| Response | Description | Body |
|---|---|---|
| 200 | Member retrieved. | `Member` |
| 404 | Member not found. | `ResourceNotFound` |
| 409 | The external customer ID matches customers in several accessible organizations. | `AmbiguousExternalCustomerID` |
| 422 | Validation Error | `HTTPValidationError` |

## PATCH /v1/customers/external/{external_id}/members/{member_external_id}

operationId: `customers:members:update_external`

Update Member by External ID

Update a member by external ID for a customer identified by its external ID.

**Scopes**: `members:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `external_id` | path | string | yes | The customer external ID. |
| `member_external_id` | path | string | yes | The member external ID. |

Request body (application/json): `MemberUpdate`

| Response | Description | Body |
|---|---|---|
| 200 | Member updated. | `Member` |
| 404 | Member not found. | `ResourceNotFound` |
| 409 | The external customer ID matches customers in several accessible organizations. | `AmbiguousExternalCustomerID` |
| 422 | Validation Error | `HTTPValidationError` |

## DELETE /v1/customers/external/{external_id}/members/{member_external_id}

operationId: `customers:members:delete_external`

Delete Member by External ID

Delete a member by external ID for a customer identified by its external ID.

**Scopes**: `members:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `external_id` | path | string | yes | The customer external ID. |
| `member_external_id` | path | string | yes | The member external ID. |

| Response | Description | Body |
|---|---|---|
| 204 | Member deleted. |  |
| 404 | Member not found. | `ResourceNotFound` |
| 409 | The external customer ID matches customers in several accessible organizations. | `AmbiguousExternalCustomerID` |
| 422 | Validation Error | `HTTPValidationError` |
