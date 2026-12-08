# Twilio - Messaging 1.0.0 — MessagingV1BrandVetting

## GET /v1/a2p/BrandRegistrations/{BrandSid}/Vettings

operationId: `ListBrandVetting`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `BrandSid` | path | string | yes | The SID of the Brand Registration resource of the vettings to read . |
| `VettingProvider` | query | `brand_vetting_enum_vetting_provider` |  | The third-party provider of the vettings to read |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/a2p/BrandRegistrations/{BrandSid}/Vettings

operationId: `CreateBrandVetting`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `BrandSid` | path | string | yes | The SID of the Brand Registration resource of the vettings to create . |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `VettingProvider` | `brand_vetting_enum_vetting_provider` | yes |  |
| `VettingId` | string |  | The unique ID of the vetting |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `messaging.v1.brand_registrations.brand_vetting` |
| 202 | Accepted | `messaging.v1.brand_registrations.brand_vetting` |

## GET /v1/a2p/BrandRegistrations/{BrandSid}/Vettings/{BrandVettingSid}

operationId: `FetchBrandVetting`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `BrandSid` | path | string | yes | The SID of the Brand Registration resource of the vettings to read . |
| `BrandVettingSid` | path | string | yes | The Twilio SID of the third-party vetting record. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `messaging.v1.brand_registrations.brand_vetting` |
