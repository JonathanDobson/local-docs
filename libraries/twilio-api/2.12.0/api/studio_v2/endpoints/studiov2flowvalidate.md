# Twilio - Studio 1.0.0 — StudioV2FlowValidate

## POST /v2/Flows/Validate

operationId: `UpdateFlowValidate`

Validate flow JSON definition

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes | The string that you assigned to describe the Flow. |
| `Status` | `flow_validate_enum_status` | yes |  |
| `Definition` | object | yes | JSON representation of flow definition. |
| `CommitMessage` | string |  | Description of change made in the revision. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `studio.v2.flow_validate` |
