# Superset 7.0.0rc3 — Current User

## GET /api/v1/me/


Get the user object

Gets the user object corresponding to the agent making the request, or returns a 401 error if the user is unauthenticated.

| Response | Description | Body |
|---|---|---|
| 200 | The current user | object |
| 401 | Unauthorized (`401`) | object |

## PUT /api/v1/me/


Update the current user

Updates the current user's first name, last name, or password.

Request body (application/json): `CurrentUserPutSchema`

| Response | Description | Body |
|---|---|---|
| 200 | User updated successfully | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |

## GET /api/v1/me/roles/


Get the user roles

Gets the user roles corresponding to the agent making the request, or returns a 401 error if the user is unauthenticated.

| Response | Description | Body |
|---|---|---|
| 200 | The current user | object |
| 401 | Unauthorized (`401`) | object |
