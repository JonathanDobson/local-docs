# Twilio - Wireless 1.0.0 — WirelessV1Sim

## GET /v1/Sims/{Sid}

operationId: `FetchSim`

Fetch a Sim resource on your Account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID or the `unique_name` of the Sim resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `wireless.v1.sim` |

## POST /v1/Sims/{Sid}

operationId: `UpdateSim`

Updates the given properties of a Sim resource on your Account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID or the `unique_name` of the Sim resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `UniqueName` | string |  | An application-defined string that uniquely identifies the resource. It can be used in place of the `sid` in the URL path to address the resource. |
| `CallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `callback_url`. Can be: `POST` or `GET`. The default is `POST`. |
| `CallbackUrl` | string (uri) |  | The URL we should call using the `callback_url` when the SIM has finished updating. When the SIM transitions from `new` to `ready` or from any status to `deactivated`, we call this URL when the status changes to an intermediate status (`ready` or `deactivated`) and again when the status changes to its final status (`active` or `canceled`). |
| `FriendlyName` | string |  | A descriptive string that you create to describe the Sim resource. It does not need to be unique. |
| `RatePlan` | string |  | The SID or unique name of the [RatePlan resource](https://www.twilio.com/docs/iot/wireless/api/rateplan-resource) to which the Sim resource should be assigned. |
| `Status` | `sim_enum_status` |  |  |
| `CommandsCallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `commands_callback_url`. Can be: `POST` or `GET`. The default is `POST`. |
| `CommandsCallbackUrl` | string (uri) |  | The URL we should call using the `commands_callback_method` when the SIM sends a [Command](https://www.twilio.com/docs/iot/wireless/api/command-resource). Your server should respond with an HTTP status code in the 200 range; any response body is ignored. |
| `SmsFallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `sms_fallback_url`. Can be: `GET` or `POST`. Default is `POST`. |
| `SmsFallbackUrl` | string (uri) |  | The URL we should call using the `sms_fallback_method` when an error occurs while retrieving or executing the TwiML requested from `sms_url`. |
| `SmsMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `sms_url`. Can be: `GET` or `POST`. Default is `POST`. |
| `SmsUrl` | string (uri) |  | The URL we should call using the `sms_method` when the SIM-connected device sends an SMS message that is not a [Command](https://www.twilio.com/docs/iot/wireless/api/command-resource). |
| `VoiceFallbackMethod` | string (http-method) enum: GET, POST |  | Deprecated. |
| `VoiceFallbackUrl` | string (uri) |  | Deprecated. |
| `VoiceMethod` | string (http-method) enum: GET, POST |  | Deprecated. |
| `VoiceUrl` | string (uri) |  | Deprecated. |
| `ResetStatus` | `sim_enum_reset_status` |  |  |
| `AccountSid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) to which the Sim resource should belong. The Account SID can only be that of the requesting Account or that of a [Subaccount](https://www.twilio.com/docs/iam/api/subaccounts) of the requesting Account. Only valid when the Sim resource's status is `new`. For more information, see the [Move SIMs between Subaccounts documentation](https://www.twilio.com/docs/iot/wireless/api/sim-resource#move-sims-between-subaccounts). |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `wireless.v1.sim` |

## DELETE /v1/Sims/{Sid}

operationId: `DeleteSim`

Delete a Sim resource on your Account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID or the `unique_name` of the Sim resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Sims

operationId: `ListSim`

Retrieve a list of Sim resources on your Account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Status` | query | `sim_enum_status` |  | Only return Sim resources with this status. |
| `Iccid` | query | string |  | Only return Sim resources with this ICCID. This will return a list with a maximum size of 1. |
| `RatePlan` | query | string |  | The SID or unique name of a [RatePlan resource](https://www.twilio.com/docs/iot/wireless/api/rateplan-resource). Only return Sim resources assigned to this RatePlan resource. |
| `EId` | query | string |  | Deprecated. |
| `SimRegistrationCode` | query | string |  | Only return Sim resources with this registration code. This will return a list with a maximum size of 1. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
