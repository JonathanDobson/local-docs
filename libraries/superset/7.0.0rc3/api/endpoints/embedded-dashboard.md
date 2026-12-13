# Superset 7.0.0rc3 — Embedded Dashboard

## GET /api/v1/embedded_dashboard/{uuid}


Get a report schedule log

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `uuid` | path | string | yes | The embedded configuration uuid |
| `uiConfig` | query | number |  | The ui config of embedded dashboard (optional). |
| `show_filters` | query | boolean |  | Show filters (optional). |
| `expand_filters` | query | boolean |  | Expand filters (optional). |
| `native_filters_key` | query | string |  | Native filters key to apply filters. (optional). |
| `permalink_key` | query | string |  | Permalink key to apply filters. (optional). |

| Response | Description | Body |
|---|---|---|
| 200 | Result contains the embedded dashboard configuration | object, string |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |
