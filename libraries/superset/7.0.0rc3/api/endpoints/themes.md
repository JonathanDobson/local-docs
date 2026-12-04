# Superset 7.0.0rc3 — Themes

## GET /api/v1/theme/


Get a list of themes

Gets a list of themes, use Rison or JSON query parameters for filtering, sorting, pagination and for selecting specific columns and metadata.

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

## POST /api/v1/theme/


Create a theme

Request body (application/json): `ThemeRestApi.post`

| Response | Description | Body |
|---|---|---|
| 201 | Theme created | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## DELETE /api/v1/theme/


Bulk delete themes

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Themes bulk delete | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/theme/_info


Get metadata information about this API resource

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Item from Model | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/theme/export/


Download multiple themes as YAML files

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Theme export | string (binary) |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/theme/import/


Import themes from a ZIP file

Request body (multipart/form-data): object

| Response | Description | Body |
|---|---|---|
| 200 | Theme imported | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/theme/related/{column_name}


Get related fields data

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `column_name` | path | string | yes |  |
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Related column data | `RelatedResponseSchema` |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/theme/system


Get the resolved system default and dark themes

Returns the same processed theme payload embedded in the page bootstrap: the resolved system default and dark themes, the default mode, and the UI theme administration flag. The client uses this to apply system theme changes live without a full page reload, keeping the result identical to what a reload would render.

| Response | Description | Body |
|---|---|---|
| 200 | Resolved system theme slice | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 500 | Fatal error (`500`) | object |

## DELETE /api/v1/theme/unset_system_dark


Clear the system dark theme

| Response | Description | Body |
|---|---|---|
| 200 | System dark theme cleared | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 500 | Fatal error (`500`) | object |

## DELETE /api/v1/theme/unset_system_default


Clear the system default theme

| Response | Description | Body |
|---|---|---|
| 200 | System default theme cleared | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/theme/{pk}


Get a theme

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

## PUT /api/v1/theme/{pk}


Update a theme

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |

Request body (application/json): `ThemeRestApi.put`

| Response | Description | Body |
|---|---|---|
| 200 | Theme updated | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## DELETE /api/v1/theme/{pk}


Delete a theme

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Theme deleted | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## PUT /api/v1/theme/{pk}/set_system_dark


Set a theme as the system dark theme

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes | The theme id |

| Response | Description | Body |
|---|---|---|
| 200 | Theme successfully set as system dark | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## PUT /api/v1/theme/{pk}/set_system_default


Set a theme as the system default theme

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes | The theme id |

| Response | Description | Body |
|---|---|---|
| 200 | Theme successfully set as system default | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |
