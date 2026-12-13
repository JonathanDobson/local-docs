# Twilio - Bulkexports 1.0.0 — BulkexportsV1Export

## GET /v1/Exports/{ResourceType}

operationId: `FetchExport`

Fetch a specific Export.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ResourceType` | path | string | yes | The type of communication – Messages, Calls, Conferences, and Participants |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `bulkexports.v1.export` |
