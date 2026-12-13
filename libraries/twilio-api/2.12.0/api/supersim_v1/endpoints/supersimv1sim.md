# Twilio - Supersim 1.0.0 — SupersimV1Sim

## GET /v1/Sims

operationId: `ListSim`

Retrieve a list of Super SIMs from your account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Status` | query | `sim_enum_status` |  | The status of the Sim resources to read. Can be `new`, `ready`, `active`, `inactive`, or `scheduled`. |
| `Fleet` | query | string |  | The SID or unique name of the Fleet to which a list of Sims are assigned. |
| `Iccid` | query | string |  | The [ICCID](https://en.wikipedia.org/wiki/Subscriber_identity_module#ICCID) associated with a Super SIM to filter the list by. Passing this parameter will always return a list containing zero or one SIMs. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Sims

operationId: `CreateSim`

Register a Super SIM to your Account

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Iccid` | string | yes | The [ICCID](https://en.wikipedia.org/wiki/Subscriber_identity_module#ICCID) of the Super SIM to be added to your Account. |
| `RegistrationCode` | string | yes | The 10-digit code required to claim the Super SIM for your Account. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `supersim.v1.sim` |

## GET /v1/Sims/{Sid}

operationId: `FetchSim`

Fetch a Super SIM instance from your account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Sim resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `supersim.v1.sim` |

## POST /v1/Sims/{Sid}

operationId: `UpdateSim`

Updates the given properties of a Super SIM instance from your account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Sim resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `UniqueName` | string |  | An application-defined string that uniquely identifies the resource. It can be used in place of the resource's `sid` in the URL to address the resource. |
| `Status` | `sim_enum_status_update` |  |  |
| `Fleet` | string |  | The SID or unique name of the Fleet to which the SIM resource should be assigned. |
| `CallbackUrl` | string (uri) |  | The URL we should call using the `callback_method` after an asynchronous update has finished. |
| `CallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `callback_url`. Can be: `GET` or `POST` and the default is POST. |
| `AccountSid` | string |  | The SID of the Account to which the Sim resource should belong. The Account SID can only be that of the requesting Account or that of a Subaccount of the requesting Account. Only valid when the Sim resource's status is new. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `supersim.v1.sim` |
| 202 | Accepted | `supersim.v1.sim` |
