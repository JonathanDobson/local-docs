# Superset 7.0.0rc3 — Dashboard Permanent Link

## GET /api/v1/dashboard/permalink/{key}


Get dashboard's permanent link state

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `key` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Returns the stored state. | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/dashboard/{pk}/permalink


Create a new dashboard's permanent link

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | string | yes |  |

Request body (application/json): `DashboardPermalinkStateSchema`

| Response | Description | Body |
|---|---|---|
| 201 | The permanent link was stored successfully. | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |
