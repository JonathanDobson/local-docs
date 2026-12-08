# Twilio - Serverless 1.0.0 — ServerlessV1FunctionVersionContent

## GET /v1/Services/{ServiceSid}/Functions/{FunctionSid}/Versions/{Sid}/Content

operationId: `FetchFunctionVersionContent`

Retrieve a the content of a specific Function Version resource.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the Service to fetch the Function Version content from. |
| `FunctionSid` | path | string | yes | The SID of the Function that is the parent of the Function Version content to fetch. |
| `Sid` | path | string | yes | The SID of the Function Version content to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `serverless.v1.service.function.function_version.function_version_content` |
