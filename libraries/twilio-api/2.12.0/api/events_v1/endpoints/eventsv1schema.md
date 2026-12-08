# Twilio - Events 1.0.0 — EventsV1Schema

## GET /v1/Schemas/{Id}

operationId: `FetchSchema`

Fetch a specific schema with its nested versions.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Id` | path | string | yes | The unique identifier of the schema. Each schema can have multiple versions, that share the same id. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `events.v1.schema` |
