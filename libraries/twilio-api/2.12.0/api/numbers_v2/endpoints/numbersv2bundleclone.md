# Twilio - Numbers 1.0.0 — NumbersV2BundleClone

## POST /v2/RegulatoryCompliance/Bundles/{BundleSid}/Clones

operationId: `CreateBundleClone`

Creates a new clone of the Bundle in target Account. It will internally create clones of all the bundle items (identities and documents) of the original bundle

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `BundleSid` | path | string | yes | The unique string that identifies the Bundle to be cloned. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `TargetAccountSid` | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) where the bundle needs to be cloned. |
| `MoveToDraft` | boolean |  | If set to true, the cloned bundle will be in the DRAFT state, else it will be twilio-approved |
| `FriendlyName` | string |  | The string that you assigned to describe the cloned bundle. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `numbers.v2.bundle_clone` |
