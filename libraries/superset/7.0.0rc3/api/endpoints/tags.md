# Superset 7.0.0rc3 — Tags

## GET /api/v1/tag/


Get a list of tags

Get a list of tags, use Rison or JSON query parameters for filtering, sorting, pagination and  for selecting specific columns and metadata.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Items from Model | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/tag/


Create a tag

Create a new Tag

Request body (application/json): `TagRestApi.post`

| Response | Description | Body |
|---|---|---|
| 201 | Tag added | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## DELETE /api/v1/tag/


Bulk delete tags

Bulk deletes tags. This will remove all tagged objects with this tag.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Deletes multiple Tags | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/tag/_info


Get metadata information about tag API endpoints

Get metadata information about this API resource

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Item from Model | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/tag/bulk_create


Bulk create tags and tagged objects

Request body (application/json): `TagPostBulkSchema`

| Response | Description | Body |
|---|---|---|
| 200 | Bulk created tags and tagged objects | `TagPostBulkResponseSchema` |
| 302 | Redirects to the current digest |  |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/tag/favorite_status/


Get favorited tags for current user

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | None | `GetFavStarIdsSchema` |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/tag/get_objects/


Get all objects associated with a tag

Get all objects associated with a tag. If tagIds is set, tags will be ignored.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `tagIds` | query | array of integer |  |  |
| `tags` | query | array of string |  |  |
| `types` | query | array of string |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | List of tagged objects associated with a Tag | object |
| 302 | Redirects to the current digest |  |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/tag/related/{column_name}


Get related fields data

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `column_name` | path | string | yes |  |
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Related column data | `RelatedResponseSchema` |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/tag/{object_type}/{object_id}/


Add tags to an object

Adds tags to an object. Creates new tags if they do not already exist.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `object_type` | path | integer | yes |  |
| `object_id` | path | integer | yes |  |

Request body (application/json): object

| Response | Description | Body |
|---|---|---|
| 201 | Tag added |  |
| 302 | Redirects to the current digest |  |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## DELETE /api/v1/tag/{object_type}/{object_id}/{tag}/


Delete a tagged object

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `tag` | path | string | yes |  |
| `object_type` | path | integer | yes |  |
| `object_id` | path | integer | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Chart delete | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/tag/{pk}


Get a tag detail information

Get an item model

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Item from Model | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## PUT /api/v1/tag/{pk}


Update a tag

Changes a Tag.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |

Request body (application/json): `TagRestApi.put`

| Response | Description | Body |
|---|---|---|
| 200 | Tag changed | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## DELETE /api/v1/tag/{pk}


Delete a tag

Delete a Tag by id. This will remove all tagged objects with this tag.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Tag deleted | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/tag/{pk}/favorites/


Marks the tag as favorite for the current user

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Tag added to favorites | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## DELETE /api/v1/tag/{pk}/favorites/


Remove the tag from the user favorite list

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Tag removed from favorites | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |
