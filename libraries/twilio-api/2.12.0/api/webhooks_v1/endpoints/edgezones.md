# Twilio - Webhooks Configuration 1.0.0 — EdgeZones

## GET /v1/Webhooks/EdgeZones

operationId: `ListEdgeZone`

List available edge zones

Returns the edge zone catalog for webhook delivery. Supports pagination via `pageSize`
and `pageToken` (see [Pagination](#section/Pagination)).

**Read-only discovery endpoint** - use this to fetch available zone IDs
before creating Settings.

### Usage

Edge zones control geographic webhook delivery. Twilio selects the best available
PoP within the zone at delivery time.

1. Call this endpoint to get available edge zones and their constituent PoPs
2. Use the zone `id` values in `Settings.edgeZones` when creating Settings

If edge zones are not specified in Settings, webhooks use the home region (same as the processing region).

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer |  | Number of items per page (max 100, reflecting the 50-resource account limit per resource type) |
| `pageToken` | query | string |  | Token for pagination |

| Response | Description | Body |
|---|---|---|
| 200 | Zone catalog with nested edge location inventory | `EdgeZonesList` |
| 401 | Authentication failed (`Unauthorized`) | `TwilioServiceErrorResponse` |
| 403 | Authenticated account does not have permission to perform this operation (`Forbidden`) | `TwilioServiceErrorResponse` |
| 429 | Rate limit exceeded (`TooManyRequests`) | `TwilioServiceErrorResponse` |
| 500 | An unexpected server error occurred (`InternalServerError`) | `TwilioServiceErrorResponse` |
