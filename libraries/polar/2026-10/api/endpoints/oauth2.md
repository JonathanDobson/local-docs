# Polar API 2026-10 — oauth2

## POST /v1/oauth2/register

operationId: `oauth2:clients:oauth2:create_client`

Create Client

Create an OAuth2 client.

Request body (application/json): `OAuth2ClientConfiguration`

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response |  |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/oauth2/register/{client_id}

operationId: `oauth2:clients:oauth2:get_client`

Get Client

Get an OAuth2 client by Client ID.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `client_id` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response |  |
| 422 | Validation Error | `HTTPValidationError` |

## PUT /v1/oauth2/register/{client_id}

operationId: `oauth2:clients:oauth2:update_client`

Update Client

Update an OAuth2 client.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `client_id` | path | string | yes |  |

Request body (application/json): `OAuth2ClientConfigurationUpdate`

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response |  |
| 422 | Validation Error | `HTTPValidationError` |

## DELETE /v1/oauth2/register/{client_id}

operationId: `oauth2:clients:oauth2:delete_client`

Delete Client

Delete an OAuth2 client.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `client_id` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 204 | Client deleted successfully. |  |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/oauth2/authorize

operationId: `oauth2:authorize`

Authorize

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | oneOf(`AuthorizeResponseUser`, `AuthorizeResponseOrganization`) |

## POST /v1/oauth2/token

operationId: `oauth2:request_token`

Request Token

Request an access token using a valid grant.

Request body (application/x-www-form-urlencoded): oneOf(`AuthorizationCodeTokenRequest`, `RefreshTokenRequest`, `WebTokenRequest`)

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `TokenResponse` |

## POST /v1/oauth2/revoke

operationId: `oauth2:revoke_token`

Revoke Token

Revoke an access token or a refresh token.

Request body (application/x-www-form-urlencoded): `RevokeTokenRequest`

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `RevokeTokenResponse` |

## POST /v1/oauth2/introspect

operationId: `oauth2:introspect_token`

Introspect Token

Get information about an access token.

Request body (application/x-www-form-urlencoded): `IntrospectTokenRequest`

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `IntrospectTokenResponse` |

## GET /v1/oauth2/userinfo

operationId: `oauth2:userinfo`

Get User Info

Get information about the authenticated user.

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | anyOf(`UserInfoUser`, `UserInfoOrganization`) |
