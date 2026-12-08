# Twilio - Numbers 1.0.0 — NumbersV2ReplaceItems

## POST /v2/RegulatoryCompliance/Bundles/{BundleSid}/ReplaceItems

operationId: `CreateReplaceItems`

Replaces all bundle items in the target bundle (specified in the path) with all the bundle items of the source bundle (specified by the from_bundle_sid body param)

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `BundleSid` | path | string | yes | The unique string that identifies the Bundle where the item assignments are going to be replaced. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FromBundleSid` | string | yes | The source bundle sid to copy the item assignments from. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `numbers.v2.regulatory_compliance.bundle.replace_items` |
