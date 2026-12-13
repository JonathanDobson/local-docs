# Twilio - Trusthub 1.0.0 — TrusthubV1TrustProductsProvisionalCopy

## GET /v1/TrustProducts/{TrustProductSid}/ProvisionalCopy

operationId: `FetchTrustProductProvisionalCopy`

Fetch the provisional copy of a given trust product.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `TrustProductSid` | path | string | yes | The unique SID identifier of the Trust Product. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `trusthub.v1.trust_product_provisional_copy` |

## POST /v1/TrustProducts/{TrustProductSid}/ProvisionalCopy

operationId: `CreateTrustProductProvisionalCopy`

Create the provisional copy for a given trust product with status: TWILIO_APPROVED, this is useful for making updates to an existing immutable trust product instance.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `TrustProductSid` | path | string | yes | The unique SID identifier of the Trust Product. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `trusthub.v1.trust_product_provisional_copy` |
