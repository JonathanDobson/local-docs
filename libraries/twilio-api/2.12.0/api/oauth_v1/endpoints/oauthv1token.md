# Twilio - Oauth 1.0.0 — OauthV1Token

## POST /v1/token

operationId: `CreateToken`

Issues a new Access token (optionally identity_token & refresh_token) in exchange of Oauth grant

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `GrantType` | string | yes | Grant type is a credential representing resource owner's authorization which can be used by client to obtain access token. |
| `ClientId` | string | yes | A 34 character string that uniquely identifies this OAuth App. |
| `ClientSecret` | string |  | The credential for confidential OAuth App. |
| `Code` | string |  | JWT token related to the authorization code grant type. |
| `RedirectUri` | string |  | The redirect uri |
| `Audience` | string |  | The targeted audience uri |
| `RefreshToken` | string |  | JWT token related to refresh access token. |
| `Scope` | string |  | The scope of token |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `oauth.v1.token` |
