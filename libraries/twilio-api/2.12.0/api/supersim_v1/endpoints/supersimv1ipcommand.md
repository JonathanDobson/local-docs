# Twilio - Supersim 1.0.0 — SupersimV1IpCommand

## GET /v1/IpCommands

operationId: `ListIpCommand`

Retrieve a list of IP Commands from your account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sim` | query | string |  | The SID or unique name of the Sim resource that IP Command was sent to or from. |
| `SimIccid` | query | string |  | The ICCID of the Sim resource that IP Command was sent to or from. |
| `Status` | query | `ip_command_enum_status` |  | The status of the IP Command. Can be: `queued`, `sent`, `received` or `failed`. See the [IP Command Status Values](https://www.twilio.com/docs/iot/supersim/api/ipcommand-resource#status-values) for a description of each. |
| `Direction` | query | `ip_command_enum_direction` |  | The direction of the IP Command. Can be `to_sim` or `from_sim`. The value of `to_sim` is synonymous with the term `mobile terminated`, and `from_sim` is synonymous with the term `mobile originated`. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/IpCommands

operationId: `CreateIpCommand`

Send an IP Command to a Super SIM.

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Sim` | string | yes | The `sid` or `unique_name` of the [Super SIM](https://www.twilio.com/docs/iot/supersim/api/sim-resource) to send the IP Command to. |
| `Payload` | string | yes | The data that will be sent to the device. The payload cannot exceed 1300 bytes. If the PayloadType is set to text, the payload is encoded in UTF-8. If PayloadType is set to binary, the payload is encoded in Base64. |
| `DevicePort` | integer | yes | The device port to which the IP Command will be sent. |
| `PayloadType` | `ip_command_enum_payload_type` |  |  |
| `CallbackUrl` | string (uri) |  | The URL we should call using the `callback_method` after we have sent the IP Command. |
| `CallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `callback_url`. Can be `GET` or `POST`, and the default is `POST`. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `supersim.v1.ip_command` |

## GET /v1/IpCommands/{Sid}

operationId: `FetchIpCommand`

Fetch IP Command instance from your account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the IP Command resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `supersim.v1.ip_command` |
