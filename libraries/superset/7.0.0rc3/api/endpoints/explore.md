# Superset 7.0.0rc3 — Explore

## GET /api/v1/explore/


Assemble Explore related information in a single endpoint

Assembles Explore related information (form_data, slice, dataset) in a single endpoint.<br/><br/> The information can be assembled from:<br/> - The cache using a form_data_key<br/> - The metadata database using a permalink_key<br/> - Build from scratch using dataset or slice identifiers.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `form_data_key` | query | string |  |  |
| `permalink_key` | query | string |  |  |
| `slice_id` | query | integer |  |  |
| `datasource_id` | query | integer |  |  |
| `datasource_type` | query | string |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Returns the initial context. | `ExploreContextSchema` |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |
