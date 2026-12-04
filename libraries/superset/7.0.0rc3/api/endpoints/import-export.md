# Superset 7.0.0rc3 — Import/export

## GET /api/v1/assets/export/


Export all assets

Gets a ZIP file with all the Superset assets (databases, datasets, charts, dashboards, saved queries) as YAML files.

| Response | Description | Body |
|---|---|---|
| 200 | ZIP file | string (binary) |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/assets/import/


Import multiple assets

Request body (multipart/form-data): object

| Response | Description | Body |
|---|---|---|
| 200 | Assets import result | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |
