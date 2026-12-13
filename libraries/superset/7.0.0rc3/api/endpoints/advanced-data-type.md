# Superset 7.0.0rc3 — Advanced Data Type

## GET /api/v1/advanced_data_type/convert


Return an AdvancedDataTypeResponse

Returns an AdvancedDataTypeResponse object populated with the passed in args.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | AdvancedDataTypeResponse object has been returned. | `AdvancedDataTypeSchema` |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/advanced_data_type/types


Return a list of available advanced data types

| Response | Description | Body |
|---|---|---|
| 200 | a successful return of the available advanced data types has taken place. | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |
