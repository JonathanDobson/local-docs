# Superset 7.0.0rc3 — Menu

## GET /api/v1/menu/


Get the menu data structure. Returns a forest like structure with the menu the user has access to

| Response | Description | Body |
|---|---|---|
| 200 | Get menu data | object |
| 401 | Unauthorized (`401`) | object |
