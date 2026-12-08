# Twilio - Events 1.0.0 — EventsV1SchemaVersion

## GET /v1/Schemas/{Id}/Versions

operationId: `ListSchemaVersion`

Retrieve a paginated list of versions of the schema.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Id` | path | string | yes | The unique identifier of the schema. Each schema can have multiple versions, that share the same id. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## GET /v1/Schemas/{Id}/Versions/{SchemaVersion}

operationId: `FetchSchemaVersion`

Fetch a specific schema and version.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Id` | path | string | yes | The unique identifier of the schema. Each schema can have multiple versions, that share the same id. |
| `SchemaVersion` | path | integer | yes | The version of the schema |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `events.v1.schema.schema_version` |
