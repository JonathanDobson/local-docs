# Twilio - Serverless 1.0.0 — ServerlessV1BuildStatusDetails

## GET /v1/Services/{ServiceSid}/Builds/{Sid}/StatusDetails

operationId: `FetchBuildStatusDetails`

Retrieve the detailed status of a specific Build resource.

Retrieve the detailed status of a specific Build resource, including the error code and message when the build has failed.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the Service to fetch the Build resource from. |
| `Sid` | path | string | yes | The SID of the Build resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `serverless.v1.service.build.build_status_details` |
