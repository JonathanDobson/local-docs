# Superset 7.0.0rc3 — Explore Form Data

## POST /api/v1/explore/form_data


Create a new form_data

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `tab_id` | query | integer |  |  |

Request body (application/json): `FormDataPostSchema`

| Response | Description | Body |
|---|---|---|
| 201 | The form_data was stored successfully. | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/explore/form_data/{key}


Get a form_data

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `key` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Returns the stored form_data. | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## PUT /api/v1/explore/form_data/{key}


Update an existing form_data

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `key` | path | string | yes |  |
| `tab_id` | query | integer |  |  |

Request body (application/json): `FormDataPutSchema`

| Response | Description | Body |
|---|---|---|
| 200 | The form_data was stored successfully. | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## DELETE /api/v1/explore/form_data/{key}


Delete a form_data

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `key` | path | string | yes | The form_data key. |
| `tab_id` | query | integer |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Deleted the stored form_data. | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |
