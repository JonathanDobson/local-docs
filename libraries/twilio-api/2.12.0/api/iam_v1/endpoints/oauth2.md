# Twilio - Iam 1.0.0 — Oauth2

## PUT /v1/Account/OAuthApps/{sid}

operationId: `UpdateOauthAppAccount`

Updates an existing OAuth app for the given OauthAppSid

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `sid` | path | string | yes | Unique ID (sid) of the OAuth app |

Request body (application/json): `iam.v1.account.VendorOauthAppUpdateRequest`

| Response | Description | Body |
|---|---|---|
| 200 | Returns updated vendor oauthApp | `iam.v1.account.VendorOauthAppCreateUpdateResponse` |
| 400 | Bad request | object |
| 401 | Unauthorized | object |
| 403 | Forbidden | object |
| 404 | Not Found | object |
| 500 | Internal Server Error | object |

## DELETE /v1/Account/OAuthApps/{sid}

operationId: `DeleteOauthAppAccount`

Deletes an oauth app for the given AccountSid

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `sid` | path | string | yes | Unique ID (sid) of the OAuth app |

| Response | Description | Body |
|---|---|---|
| 204 | Successfully deleted the OAuth app. No content returned. |  |
| 400 | Bad request | object |
| 401 | Unauthorized | object |
| 403 | Forbidden | object |
| 500 | Internal Server Error | object |

## POST /v1/Account/OAuthApps

operationId: `CreateOauthAppAccount`

Creates an oauth app for the given AccountSid

Request body (application/json): `iam.v1.account.VendorOauthAppCreateRequest`

| Response | Description | Body |
|---|---|---|
| 201 | Returns newly created vendor oauthApp | `iam.v1.account.VendorOauthAppCreateUpdateResponse` |
| 400 | Bad request | object |
| 401 | Unauthorized | object |
| 403 | Forbidden | object |
| 500 | Internal Server Error | object |
