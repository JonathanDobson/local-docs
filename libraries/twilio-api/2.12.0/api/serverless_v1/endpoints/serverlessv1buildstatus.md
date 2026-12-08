# Twilio - Serverless 1.0.0 — ServerlessV1BuildStatus

## GET /v1/Services/{ServiceSid}/Builds/{Sid}/Status

operationId: `FetchBuildStatus`

Retrieve a specific Build resource.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the Service to fetch the Build resource from. |
| `Sid` | path | string | yes | The SID of the Build resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `serverless.v1.service.build.build_status` |
