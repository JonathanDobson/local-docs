# Superset 7.0.0rc3 — CacheRestApi

## POST /api/v1/cachekey/invalidate


Invalidate cache records and remove the database records

Takes a list of datasources, finds and invalidates the associated cache records and removes the database records.

Request body (application/json): `CacheInvalidationRequestSchema`

| Response | Description | Body |
|---|---|---|
| 201 | cache was successfully invalidated |  |
| 400 | Bad request (`400`) | object |
| 500 | Fatal error (`500`) | object |
