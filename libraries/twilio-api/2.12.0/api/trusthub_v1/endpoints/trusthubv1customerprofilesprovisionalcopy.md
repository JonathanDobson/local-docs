# Twilio - Trusthub 1.0.0 — TrusthubV1CustomerProfilesProvisionalCopy

## GET /v1/CustomerProfiles/{CustomerProfileSid}/ProvisionalCopy

operationId: `FetchCustomerProfileProvisionalCopy`

Fetch the provisional copy of a given customer profile.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `CustomerProfileSid` | path | string | yes | The unique SID identifier of the Customer Profile. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `trusthub.v1.customer_profile_provisional_copy` |

## POST /v1/CustomerProfiles/{CustomerProfileSid}/ProvisionalCopy

operationId: `CreateCustomerProfileProvisionalCopy`

Create the provisional copy for a given customer profile with status: TWILIO_APPROVED, this is useful for making updates to an existing immutable customer profile instance.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `CustomerProfileSid` | path | string | yes | The unique SID identifier of the Customer Profile. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `trusthub.v1.customer_profile_provisional_copy` |
