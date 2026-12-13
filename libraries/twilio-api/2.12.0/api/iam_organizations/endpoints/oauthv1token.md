# Organization Public API 1.0.0 — OauthV1Token

## POST /v1/token

operationId: `CreateToken`

Issues a new Access token (optionally identity_token & refresh_token) in exchange of Oauth grant

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `grant_type` | string | yes | Grant type is a credential representing resource owner's authorization which can be used by client to obtain access token. |
| `client_id` | string | yes | A 34 character string that uniquely identifies this OAuth App. |
| `client_secret` | string |  | The credential for confidential OAuth App. |
| `code` | string |  | JWT token related to the authorization code grant type. |
| `redirect_uri` | string |  | The redirect uri |
| `audience` | string |  | The targeted audience uri |
| `refresh_token` | string |  | JWT token related to refresh access token. |
| `scope` | string |  | The scope of token |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `oauth.v1.token` |
