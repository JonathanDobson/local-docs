# Superset 7.0.0rc3 — LogRestApi

## GET /api/v1/log/


Get a list of logs

Gets a list of logs, use Rison or JSON query parameters for filtering, sorting, pagination and  for selecting specific columns and metadata.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Items from Model | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/log/


Request body (application/json): `LogRestApi.post`

| Response | Description | Body |
|---|---|---|
| 201 | Item inserted | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/log/recent_activity/


Get recent activity data for a user

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `user_id` | path | integer | yes | The id of the user |
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | A List of recent activity objects | `RecentActivityResponseSchema` |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/log/{pk}


Get a log detail information

Get an item model

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Item from Model | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |
