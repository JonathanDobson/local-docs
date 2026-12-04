# Superset 7.0.0rc3 — Explore Permanent Link

## POST /api/v1/explore/permalink


Create a new permanent link

Request body (application/json): `ExplorePermalinkStateSchema`

| Response | Description | Body |
|---|---|---|
| 201 | The permanent link was stored successfully. | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/explore/permalink/{key}


Get chart's permanent link state

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `key` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Returns the stored form_data. | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |
