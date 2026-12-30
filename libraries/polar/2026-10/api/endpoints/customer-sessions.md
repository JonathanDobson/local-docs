# Polar API 2026-10 — customer-sessions

## POST /v1/customer-sessions/

operationId: `customer-sessions:create`

Create Customer Session

Create a customer session.

This automatically creates a member session for the owner member
of the customer.

**Scopes**: `customer_sessions:write`

Request body (application/json): anyOf(`CustomerSessionCustomerIDCreate`, `CustomerSessionCustomerExternalIDCreate`)

| Response | Description | Body |
|---|---|---|
| 201 | Customer session created. | `CustomerSession` |
| 409 | The external customer ID matches customers in several accessible organizations. | `AmbiguousExternalCustomerID` |
| 422 | Validation Error | `HTTPValidationError` |
