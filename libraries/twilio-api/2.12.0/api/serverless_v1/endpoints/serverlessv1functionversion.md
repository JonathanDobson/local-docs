# Twilio - Serverless 1.0.0 — ServerlessV1FunctionVersion

## GET /v1/Services/{ServiceSid}/Functions/{FunctionSid}/Versions

operationId: `ListFunctionVersion`

Retrieve a list of all Function Version resources.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the Service to read the Function Version resources from. |
| `FunctionSid` | path | string | yes | The SID of the function that is the parent of the Function Version resources to read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## GET /v1/Services/{ServiceSid}/Functions/{FunctionSid}/Versions/{Sid}

operationId: `FetchFunctionVersion`

Retrieve a specific Function Version resource.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the Service to fetch the Function Version resource from. |
| `FunctionSid` | path | string | yes | The SID of the function that is the parent of the Function Version resource to fetch. |
| `Sid` | path | string | yes | The SID of the Function Version resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `serverless.v1.service.function.function_version` |
