# User OAuth API 1.0.0 — OauthV2Authorize

## GET /v2/authorize

operationId: `FetchOauth2Authorize`

Retrieves authorize uri

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `response_type` | query | string |  |  |
| `client_id` | query | string |  |  |
| `redirect_uri` | query | string |  |  |
| `scope` | query | string |  |  |
| `state` | query | string |  |  |
| `code_challenge` | query | string |  |  |
| `code_challenge_method` | query | string enum: S256 |  |  |

| Response | Description | Body |
|---|---|---|
| 302 | Found | `oauth.v2.authorize` |
| 400 | Client provided invalid parameters response (`ErrorClientErrorResponse`) | `Error` |
