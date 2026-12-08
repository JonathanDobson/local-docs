# User OAuth API 1.0.0 — OauthV2Token

## POST /v2/token

operationId: `CreateOauth2Token`

Issues a new Access token (optionally identity_token & refresh_token) in exchange of Oauth grant

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `account_sid` | query | string |  | Optional Account SID to perform on behalf of requests. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `grant_type` | string | yes | Grant type is a credential representing resource owner's authorization which can be used by client to obtain access token. |
| `client_id` | string |  | A 34 character string that uniquely identifies this OAuth App. |
| `client_secret` | string |  | The credential for confidential OAuth App. |
| `code` | string |  | JWT token related to the authorization code grant type. |
| `redirect_uri` | string |  | The redirect uri |
| `audience` | string |  | The targeted audience uri |
| `refresh_token` | string |  | JWT token related to refresh access token. |
| `scope` | string |  | The scope of token |
| `code_verifier` | string |  | The PKCE code verifier used to generate the code_challenge in the authorization request. |

| Response | Description | Body |
|---|---|---|
| 200 | Created | `V2Oauth2TokenResponse` |
| 400 | Client provided invalid parameters response (`ErrorClientErrorResponse`) | `Error` |
| 500 | Generic error response (`ErrorResponse`) | `Error` |
