# Superset 7.0.0rc3 — Annotation Layers

## GET /api/v1/annotation_layer/


Get a list of annotation layers

Gets a list of annotation layers, use Rison or JSON query parameters for filtering, sorting, pagination and for selecting specific columns and metadata.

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

## POST /api/v1/annotation_layer/


Create an annotation layer

Request body (application/json): `AnnotationLayerRestApi.post`

| Response | Description | Body |
|---|---|---|
| 201 | Annotation added | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## DELETE /api/v1/annotation_layer/


Delete multiple annotation layers in a bulk operation

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | CSS templates bulk delete | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/annotation_layer/_info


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

## GET /api/v1/annotation_layer/related/{column_name}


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

## GET /api/v1/annotation_layer/{pk}


Get an annotation layer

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

## PUT /api/v1/annotation_layer/{pk}


Update an annotation layer

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes | The annotation layer pk for this annotation |

Request body (application/json): `AnnotationLayerRestApi.put`

| Response | Description | Body |
|---|---|---|
| 200 | Annotation changed | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## DELETE /api/v1/annotation_layer/{pk}


Delete annotation layer

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes | The annotation layer pk for this annotation |

| Response | Description | Body |
|---|---|---|
| 200 | Item deleted | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/annotation_layer/{pk}/annotation/


Get a list of annotation layers

Gets a list of annotation layers, use Rison or JSON query parameters for filtering, sorting, pagination and for selecting specific columns and metadata.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes | The annotation layer id for this annotation |
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Items from Annotations | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/annotation_layer/{pk}/annotation/


Create an annotation layer

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes | The annotation layer pk for this annotation |

Request body (application/json): `AnnotationRestApi.post`

| Response | Description | Body |
|---|---|---|
| 201 | Annotation added | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## DELETE /api/v1/annotation_layer/{pk}/annotation/


Bulk delete annotation layers

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes | The annotation layer pk for this annotation |
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Annotations bulk delete | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/annotation_layer/{pk}/annotation/{annotation_id}


Get an annotation layer

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes | The annotation layer pk for this annotation |
| `annotation_id` | path | integer | yes | The annotation pk |
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Item from Model | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## PUT /api/v1/annotation_layer/{pk}/annotation/{annotation_id}


Update an annotation layer

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes | The annotation layer pk for this annotation |
| `annotation_id` | path | integer | yes | The annotation pk for this annotation |

Request body (application/json): `AnnotationRestApi.put`

| Response | Description | Body |
|---|---|---|
| 200 | Annotation changed | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## DELETE /api/v1/annotation_layer/{pk}/annotation/{annotation_id}


Delete annotation layer

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes | The annotation layer pk for this annotation |
| `annotation_id` | path | integer | yes | The annotation pk for this annotation |

| Response | Description | Body |
|---|---|---|
| 200 | Item deleted | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |
