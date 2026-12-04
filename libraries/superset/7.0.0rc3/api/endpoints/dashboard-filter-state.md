# Superset 7.0.0rc3 — Dashboard Filter State

## POST /api/v1/dashboard/{pk}/filter_state


Create a dashboard's filter state

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |
| `tab_id` | query | integer |  |  |

Request body (application/json): `TemporaryCachePostSchema`

| Response | Description | Body |
|---|---|---|
| 201 | The value was stored successfully. | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/dashboard/{pk}/filter_state/{key}


Get a dashboard's filter state value

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |
| `key` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Returns the stored value. | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## PUT /api/v1/dashboard/{pk}/filter_state/{key}


Update a dashboard's filter state value

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |
| `key` | path | string | yes |  |
| `tab_id` | query | integer |  |  |

Request body (application/json): `TemporaryCachePutSchema`

| Response | Description | Body |
|---|---|---|
| 200 | The value was stored successfully. | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## DELETE /api/v1/dashboard/{pk}/filter_state/{key}


Delete a dashboard's filter state value

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |
| `key` | path | string | yes | The value key. |
| `tab_id` | query | integer |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Deleted the stored value. | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |
