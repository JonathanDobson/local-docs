# Twilio - Wireless 1.0.0 — WirelessV1Command

## GET /v1/Commands/{Sid}

operationId: `FetchCommand`

Fetch a Command instance from your account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Command resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `wireless.v1.command` |

## DELETE /v1/Commands/{Sid}

operationId: `DeleteCommand`

Delete a Command instance from your account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Command resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Commands

operationId: `ListCommand`

Retrieve a list of Commands from your account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sim` | query | string |  | The `sid` or `unique_name` of the [Sim resources](https://www.twilio.com/docs/iot/wireless/api/sim-resource) to read. |
| `Status` | query | `command_enum_status` |  | The status of the resources to read. Can be: `queued`, `sent`, `delivered`, `received`, or `failed`. |
| `Direction` | query | `command_enum_direction` |  | Only return Commands with this direction value. |
| `Transport` | query | `command_enum_transport` |  | Only return Commands with this transport value. Can be: `sms` or `ip`. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Commands

operationId: `CreateCommand`

Send a Command to a Sim.

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Command` | string | yes | The message body of the Command. Can be plain text in text mode or a Base64 encoded byte string in binary mode. |
| `Sim` | string |  | The `sid` or `unique_name` of the [SIM](https://www.twilio.com/docs/iot/wireless/api/sim-resource) to send the Command to. |
| `CallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `callback_url`. Can be: `POST` or `GET`, and the default is `POST`. |
| `CallbackUrl` | string (uri) |  | The URL we call using the `callback_url` when the Command has finished sending, whether the command was delivered or it failed. |
| `CommandMode` | `command_enum_command_mode` |  |  |
| `IncludeSid` | string |  | Whether to include the SID of the command in the message body. Can be: `none`, `start`, or `end`, and the default behavior is `none`. When sending a Command to a SIM in text mode, we can automatically include the SID of the Command in the message body, which could be used to ensure that the device does not process the same Command more than once. A value of `start` will prepend the message with the Command SID, and `end` will append it to the end, separating the Command SID from the message body with a space. The length of the Command SID is included in the 160 character limit so the SMS body must be 128 characters or less before the Command SID is included. |
| `DeliveryReceiptRequested` | boolean |  | Whether to request delivery receipt from the recipient. For Commands that request delivery receipt, the Command state transitions to 'delivered' once the server has received a delivery receipt from the device. The default value is `true`. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `wireless.v1.command` |
