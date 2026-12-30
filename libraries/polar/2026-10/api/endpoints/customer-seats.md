# Polar API 2026-10 — customer-seats

## GET /v1/customer-seats

operationId: `customer-seats:list_seats`

List Seats

List seats for a subscription or order.

**Scopes**: `customer_seats:read`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `subscription_id` | query | anyOf(string (uuid4), null) |  |  |
| `order_id` | query | anyOf(string (uuid4), null) |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `SeatsList` |
| 401 | Authentication required |  |
| 403 | Not permitted |  |
| 404 | Subscription or order not found |  |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/customer-seats

operationId: `customer-seats:assign_seat`

Assign Seat

Assign a seat for a subscription or order.

**Scopes**: `customer_seats:write`

Request body (application/json): `SeatAssign`

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `CustomerSeat` |
| 400 | No available seats or customer already has a seat |  |
| 401 | Authentication required |  |
| 403 | Not permitted |  |
| 404 | Subscription, order, or customer not found |  |
| 422 | Validation Error | `HTTPValidationError` |

## DELETE /v1/customer-seats/{seat_id}

operationId: `customer-seats:revoke_seat`

Revoke Seat

Revoke a customer seat.

**Scopes**: `customer_seats:write`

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

## POST /v1/customer-seats/{seat_id}/resend

operationId: `customer-seats:resend_invitation`

Resend Invitation

Resend an invitation for a pending customer seat.

**Scopes**: `customer_seats:write`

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

## GET /v1/customer-seats/claim/{invitation_token}

operationId: `customer-seats:get_claim_info`

Get Claim Info

Get claim information for a customer seat invitation.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `invitation_token` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `SeatClaimInfo` |
| 400 | Invalid or expired invitation token |  |
| 403 | Seat-based pricing not enabled for organization |  |
| 404 | Seat not found |  |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/customer-seats/claim

operationId: `customer-seats:claim_seat`

Claim Seat

Claim a customer seat with an invitation token.

Request body (application/json): `SeatClaim`

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `CustomerSeatClaimResponse` |
| 400 | Invalid, expired, or already claimed token |  |
| 403 | Seat-based pricing not enabled for organization |  |
| 422 | Validation Error | `HTTPValidationError` |
