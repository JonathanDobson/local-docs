# Twilio - Studio 1.0.0 — StudioV2FlowRevision

## GET /v2/Flows/{Sid}/Revisions

operationId: `ListFlowRevision`

Retrieve a list of all Flows revisions.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Flow resource to fetch. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## GET /v2/Flows/{Sid}/Revisions/{Revision}

operationId: `FetchFlowRevision`

Retrieve a specific Flow revision.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Flow resource to fetch. |
| `Revision` | path | string | yes | Specific Revision number or can be `LatestPublished` and `LatestRevision`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `studio.v2.flow.flow_revision` |
