# Twilio - Iam 1.0.0 — IamV1ApiKey

## GET /v1/Keys/{Sid}

operationId: `FetchKey`

Fetch a specific Key.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Key resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `iam.v1.key` |

## POST /v1/Keys/{Sid}

operationId: `UpdateKey`

Update a specific Key.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Key resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | A descriptive string that you create to describe the resource. It can be up to 64 characters long. |
| `Policy` | object |  | The \`Policy\` object is a collection that specifies the allowed Twilio permissions for the restricted key. For more information on the permissions available with restricted API keys, refer to the [Twilio documentation](https://www.twilio.com/docs/iam/api-keys/restricted-api-keys#permissions-available-with-restricted-api-keys). |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `iam.v1.key` |

## DELETE /v1/Keys/{Sid}

operationId: `DeleteKey`

Delete a specific Key.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Key resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
