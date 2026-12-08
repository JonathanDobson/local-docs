# Twilio - Supersim 1.0.0 — SupersimV1Fleet

## GET /v1/Fleets

operationId: `ListFleet`

Retrieve a list of Fleets from your account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `NetworkAccessProfile` | query | string |  | The SID or unique name of the Network Access Profile that controls which cellular networks the Fleet's SIMs can connect to. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Fleets

operationId: `CreateFleet`

Create a Fleet

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `NetworkAccessProfile` | string | yes | The SID or unique name of the Network Access Profile that will control which cellular networks the Fleet's SIMs can connect to. |
| `UniqueName` | string |  | An application-defined string that uniquely identifies the resource. It can be used in place of the resource's `sid` in the URL to address the resource. |
| `DataEnabled` | boolean |  | Defines whether SIMs in the Fleet are capable of using 2G/3G/4G/LTE/CAT-M data connectivity. Defaults to `true`. |
| `DataLimit` | integer |  | The total data usage (download and upload combined) in Megabytes that each Super SIM assigned to the Fleet can consume during a billing period (normally one month). Value must be between 1MB (1) and 2TB (2,000,000). Defaults to 1GB (1,000). |
| `IpCommandsUrl` | string (uri) |  | The URL that will receive a webhook when a Super SIM in the Fleet is used to send an IP Command from your device to a special IP address. Your server should respond with an HTTP status code in the 200 range; any response body will be ignored. |
| `IpCommandsMethod` | string (http-method) enum: GET, POST |  | A string representing the HTTP method to use when making a request to `ip_commands_url`. Can be one of `POST` or `GET`. Defaults to `POST`. |
| `SmsCommandsEnabled` | boolean |  | Defines whether SIMs in the Fleet are capable of sending and receiving machine-to-machine SMS via Commands. Defaults to `true`. |
| `SmsCommandsUrl` | string (uri) |  | The URL that will receive a webhook when a Super SIM in the Fleet is used to send an SMS from your device to the SMS Commands number. Your server should respond with an HTTP status code in the 200 range; any response body will be ignored. |
| `SmsCommandsMethod` | string (http-method) enum: GET, POST |  | A string representing the HTTP method to use when making a request to `sms_commands_url`. Can be one of `POST` or `GET`. Defaults to `POST`. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `supersim.v1.fleet` |

## GET /v1/Fleets/{Sid}

operationId: `FetchFleet`

Fetch a Fleet instance from your account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Fleet resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `supersim.v1.fleet` |

## POST /v1/Fleets/{Sid}

operationId: `UpdateFleet`

Updates the given properties of a Super SIM Fleet instance from your account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Fleet resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `UniqueName` | string |  | An application-defined string that uniquely identifies the resource. It can be used in place of the resource's `sid` in the URL to address the resource. |
| `NetworkAccessProfile` | string |  | The SID or unique name of the Network Access Profile that will control which cellular networks the Fleet's SIMs can connect to. |
| `IpCommandsUrl` | string (uri) |  | The URL that will receive a webhook when a Super SIM in the Fleet is used to send an IP Command from your device to a special IP address. Your server should respond with an HTTP status code in the 200 range; any response body will be ignored. |
| `IpCommandsMethod` | string (http-method) enum: GET, POST |  | A string representing the HTTP method to use when making a request to `ip_commands_url`. Can be one of `POST` or `GET`. Defaults to `POST`. |
| `SmsCommandsUrl` | string (uri) |  | The URL that will receive a webhook when a Super SIM in the Fleet is used to send an SMS from your device to the SMS Commands number. Your server should respond with an HTTP status code in the 200 range; any response body will be ignored. |
| `SmsCommandsMethod` | string (http-method) enum: GET, POST |  | A string representing the HTTP method to use when making a request to `sms_commands_url`. Can be one of `POST` or `GET`. Defaults to `POST`. |
| `DataLimit` | integer |  | The total data usage (download and upload combined) in Megabytes that each Super SIM assigned to the Fleet can consume during a billing period (normally one month). Value must be between 1MB (1) and 2TB (2,000,000). Defaults to 1GB (1,000). |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `supersim.v1.fleet` |
