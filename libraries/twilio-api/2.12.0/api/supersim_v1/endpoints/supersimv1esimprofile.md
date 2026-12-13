# Twilio - Supersim 1.0.0 — SupersimV1EsimProfile

## GET /v1/ESimProfiles

operationId: `ListEsimProfile`

Retrieve a list of eSIM Profiles.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Eid` | query | string |  | List the eSIM Profiles that have been associated with an EId. |
| `SimSid` | query | string |  | Find the eSIM Profile resource related to a [Sim](https://www.twilio.com/docs/iot/supersim/api/sim-resource) resource by providing the SIM SID. Will always return an array with either 1 or 0 records. |
| `Status` | query | `esim_profile_enum_status` |  | List the eSIM Profiles that are in a given status. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/ESimProfiles

operationId: `CreateEsimProfile`

Order an eSIM Profile.

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `CallbackUrl` | string |  | The URL we should call using the `callback_method` when the status of the eSIM Profile changes. At this stage of the eSIM Profile pilot, the a request to the URL will only be called when the ESimProfile resource changes from `reserving` to `available`. |
| `CallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `callback_url`. Can be: `GET` or `POST` and the default is POST. |
| `GenerateMatchingId` | boolean |  | When set to `true`, a value for `Eid` does not need to be provided. Instead, when the eSIM profile is reserved, a matching ID will be generated and returned via the `matching_id` property. This identifies the specific eSIM profile that can be used by any capable device to claim and download the profile. |
| `Eid` | string |  | Identifier of the eUICC that will claim the eSIM Profile. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `supersim.v1.esim_profile` |

## GET /v1/ESimProfiles/{Sid}

operationId: `FetchEsimProfile`

Fetch an eSIM Profile.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the eSIM Profile resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `supersim.v1.esim_profile` |
