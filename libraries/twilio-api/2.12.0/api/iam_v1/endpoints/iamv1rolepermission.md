# Twilio - Iam 1.0.0 — IamV1RolePermission

## GET /v1/Roles/{RoleSid}/Permissions

operationId: `ListRolePermission`

List resolved permissions for a role

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `RoleSid` | path | string | yes | The SID of the Role for which Permissions will be fetched. |
| `PageSize` | query | integer (int32) |  | How many resources to return in each list page. The default is 50, and the maximum is 100. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
