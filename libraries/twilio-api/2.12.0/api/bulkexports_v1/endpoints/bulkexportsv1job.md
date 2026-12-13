# Twilio - Bulkexports 1.0.0 — BulkexportsV1Job

## GET /v1/Exports/Jobs/{JobSid}

operationId: `FetchJob`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `JobSid` | path | string | yes | The unique string that that we created to identify the Bulk Export job |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `bulkexports.v1.export.job` |

## DELETE /v1/Exports/Jobs/{JobSid}

operationId: `DeleteJob`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `JobSid` | path | string | yes | The unique string that that we created to identify the Bulk Export job |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
