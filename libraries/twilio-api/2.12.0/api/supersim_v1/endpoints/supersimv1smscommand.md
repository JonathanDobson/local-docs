# Twilio - Supersim 1.0.0 — SupersimV1SmsCommand

## GET /v1/SmsCommands

operationId: `ListSmsCommand`

Retrieve a list of SMS Commands from your account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sim` | query | string |  | The SID or unique name of the Sim resource that SMS Command was sent to or from. |
| `Status` | query | `sms_command_enum_status` |  | The status of the SMS Command. Can be: `queued`, `sent`, `delivered`, `received` or `failed`. See the [SMS Command Status Values](https://www.twilio.com/docs/iot/supersim/api/smscommand-resource#status-values) for a description of each. |
| `Direction` | query | `sms_command_enum_direction` |  | The direction of the SMS Command. Can be `to_sim` or `from_sim`. The value of `to_sim` is synonymous with the term `mobile terminated`, and `from_sim` is synonymous with the term `mobile originated`. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/SmsCommands

operationId: `CreateSmsCommand`

Send SMS Command to a Sim.

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Sim` | string | yes | The `sid` or `unique_name` of the [SIM](https://www.twilio.com/docs/iot/supersim/api/sim-resource) to send the SMS Command to. |
| `Payload` | string | yes | The message body of the SMS Command. |
| `CallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `callback_url`. Can be: `GET` or `POST` and the default is POST. |
| `CallbackUrl` | string (uri) |  | The URL we should call using the `callback_method` after we have sent the command. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `supersim.v1.sms_command` |

## GET /v1/SmsCommands/{Sid}

operationId: `FetchSmsCommand`

Fetch SMS Command instance from your account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the SMS Command resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `supersim.v1.sms_command` |
