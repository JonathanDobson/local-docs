# Superset 7.0.0rc3 — Security

## GET /api/v1/security/csrf_token/


Get the CSRF token

| Response | Description | Body |
|---|---|---|
| 200 | Result contains the CSRF token | object |
| 401 | Unauthorized (`401`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/security/guest_token/


Get a guest token

Request body (application/json): `GuestTokenCreate`

| Response | Description | Body |
|---|---|---|
| 200 | Result contains the guest token | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/security/login


Authenticate and get a JWT access and refresh token

Request body (application/json): object

| Response | Description | Body |
|---|---|---|
| 200 | Authentication Successful | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/security/refresh


Use the refresh token to get a new JWT access token

| Response | Description | Body |
|---|---|---|
| 200 | Refresh Successful | object |
| 401 | Unauthorized (`401`) | object |
| 500 | Fatal error (`500`) | object |
