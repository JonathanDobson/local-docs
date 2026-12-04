# Superset 7.0.0rc3 — Database

## GET /api/v1/database/


Get a list of databases

Gets a list of databases, use Rison or JSON query parameters for filtering, sorting, pagination and  for selecting specific columns and metadata.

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

## POST /api/v1/database/


Create a new database

Request body (application/json): `DatabaseRestApi.post`

| Response | Description | Body |
|---|---|---|
| 201 | Database added | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/database/_info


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

## GET /api/v1/database/available/


Get names of databases currently available

| Response | Description | Body |
|---|---|---|
| 200 | Database names | array of object |
| 400 | Bad request (`400`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/database/export/


Download database(s) and associated dataset(s) as a zip file

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | A zip file with database(s) and dataset(s) as YAML | string (binary) |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/database/import/


Import database(s) with associated datasets

Request body (multipart/form-data): object

| Response | Description | Body |
|---|---|---|
| 200 | Database import result | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/database/oauth2/


Receive personal access tokens from OAuth2

-> Receive and store personal access tokens from OAuth for user-level authorization

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `state` | query | string |  |  |
| `code` | query | string |  |  |
| `scope` | query | string |  |  |
| `error` | query | string |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | A dummy self-closing HTML page | string |
| 400 | Bad request (`400`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/database/related/{column_name}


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

## POST /api/v1/database/test_connection/


Test a database connection

Request body (application/json): `DatabaseTestConnectionSchema`

| Response | Description | Body |
|---|---|---|
| 200 | Database Test Connection | object |
| 400 | Bad request (`400`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/database/upload_metadata/


Upload a file and returns file metadata

Request body (multipart/form-data): `UploadFileMetadataPostSchema`

| Response | Description | Body |
|---|---|---|
| 200 | Upload response | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 413 | Payload too large, file exceeds the maximum allowed size | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/database/validate_parameters/


Validate database connection parameters

Request body (application/json): `DatabaseValidateParametersSchema`

| Response | Description | Body |
|---|---|---|
| 200 | Database Test Connection | object |
| 400 | Bad request (`400`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/database/{pk}


Get a database

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes | The database id |

| Response | Description | Body |
|---|---|---|
| 200 | Database | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## PUT /api/v1/database/{pk}


Change a database

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |

Request body (application/json): `DatabaseRestApi.put`

| Response | Description | Body |
|---|---|---|
| 200 | Database changed | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## DELETE /api/v1/database/{pk}


Delete a database

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Database deleted | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/database/{pk}/catalogs/


Get all catalogs from a database

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes | The database id |
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | A List of all catalogs from the database | `CatalogsResponseSchema` |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/database/{pk}/connection


Get a database connection info

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes | The database id |

| Response | Description | Body |
|---|---|---|
| 200 | Database with connection info | `DatabaseConnectionSchema` |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/database/{pk}/function_names/


Get function names supported by a database

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Query result | `DatabaseFunctionNamesResponse` |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/database/{pk}/related_objects/


Get charts and dashboards count associated to a database

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Query result | `DatabaseRelatedObjectsResponse` |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/database/{pk}/schemas/


Get all schemas from a database

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes | The database id |
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | A List of all schemas from the database | `SchemasResponseSchema` |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/database/{pk}/schemas_access_for_file_upload/


The list of the database schemas where to upload information

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | The list of the database schemas where to upload information | `DatabaseSchemaAccessForFileUploadResponse` |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/database/{pk}/select_star/{table_name}/


Get database select star for table

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes | The database id |
| `table_name` | path | string | yes | Table name |
| `schema_name` | path | string | yes | Table schema |

| Response | Description | Body |
|---|---|---|
| 200 | SQL statement for a select star for table | `SelectStarResponseSchema` |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/database/{pk}/select_star/{table_name}/{schema_name}/


Get database select star for table

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes | The database id |
| `table_name` | path | string | yes | Table name |
| `schema_name` | path | string | yes | Table schema |

| Response | Description | Body |
|---|---|---|
| 200 | SQL statement for a select star for table | `SelectStarResponseSchema` |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/database/{pk}/sync_permissions/


Re-sync all permissions for a database connection

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes | The database connection ID |

| Response | Description | Body |
|---|---|---|
| 200 | Task created to sync permissions. | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/database/{pk}/table/{table_name}/{schema_name}/


Get database table metadata

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes | The database id |
| `table_name` | path | string | yes | Table name |
| `schema_name` | path | string | yes | Table schema |

| Response | Description | Body |
|---|---|---|
| 200 | Table metadata information | `TableMetadataResponseSchema` |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/database/{pk}/table_extra/{table_name}/{schema_name}/


Get table extra metadata

Response depends on each DB engine spec normally focused on partitions.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes | The database id |
| `table_name` | path | string | yes | Table name |
| `schema_name` | path | string | yes | Table schema |

| Response | Description | Body |
|---|---|---|
| 200 | Table extra metadata information | `TableExtraMetadataResponseSchema` |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/database/{pk}/table_metadata/


Get table metadata

Metadata associated with the table (columns, indexes, etc.)

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes | The database id |
| `name` | query | string | yes | Table name |
| `schema` | query | string |  | Optional table schema, if not passed default schema will be used |
| `catalog` | query | string |  | Optional table catalog, if not passed default catalog will be used |

| Response | Description | Body |
|---|---|---|
| 200 | Table metadata information | `TableExtraMetadataResponseSchema` |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/database/{pk}/table_metadata/extra/


Get table extra metadata

Extra metadata associated with the table (partitions, description, etc.)

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes | The database id |
| `name` | query | string | yes | Table name |
| `schema` | query | string |  | Optional table schema, if not passed the schema configured in the database will be used |
| `catalog` | query | string |  | Optional table catalog, if not passed the catalog configured in the database will be used |

| Response | Description | Body |
|---|---|---|
| 200 | Table extra metadata information | `TableExtraMetadataResponseSchema` |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/database/{pk}/tables/


Get a list of tables for given database

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes | The database id |
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Tables list | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/database/{pk}/upload/


Upload a file to a database table

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |

Request body (multipart/form-data): `UploadPostSchema`

| Response | Description | Body |
|---|---|---|
| 201 | CSV upload response | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 413 | Payload too large, file exceeds the maximum allowed size | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/database/{pk}/validate_sql/


Validate arbitrary SQL

Validates that arbitrary SQL is acceptable for the given database.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |

Request body (application/json): `ValidateSQLRequest`

| Response | Description | Body |
|---|---|---|
| 200 | Validation result | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |
