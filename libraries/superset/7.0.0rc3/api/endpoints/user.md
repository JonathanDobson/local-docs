# Superset 7.0.0rc3 — User

## GET /api/v1/user/{user_id}/avatar.png


Get the user avatar

Gets the avatar URL for the user with the given ID, or returns a 401 error if the user is unauthenticated.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `user_id` | path | string | yes | The ID of the user |

| Response | Description | Body |
|---|---|---|
| 301 | A redirect to the user's avatar URL |  |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
