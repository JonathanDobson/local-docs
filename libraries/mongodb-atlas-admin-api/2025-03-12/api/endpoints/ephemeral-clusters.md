# MongoDB Atlas Administration API 2.0 — Ephemeral Clusters

## GET /api/atlas/v2/unauth/ephemeralClusters/{clusterId}

operationId: `getEphemeralCluster`

Return One Ephemeral Atlas Cluster

Returns the details for one Atlas Ephemeral cluster.

To learn more about Ephemeral clusters, see [Create an Atlas Ephemeral Cluster](https://dochub.mongodb.org/core/create-ephemeral-cluster) in the MongoDB Atlas documentation.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `clusterId` | path | string | yes | Unique ID of the ephemeral cluster to look up. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `EphemeralClusterStatusResponse` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## POST /api/atlas/v2/unauth/ephemeralClusters:create

operationId: `createEphemeralCluster`

Create One Ephemeral Atlas Cluster

Creates an Atlas Ephemeral cluster and returns its connection and claim details.

An Ephemeral cluster is a temporary Free cluster that you can create and connect to without an Atlas account. Atlas pauses the cluster 2 days after creation and deletes it 7 days after creation unless you claim it to an Atlas account.

Claiming an Ephemeral cluster converts it into a standard Free cluster with no expiration date and moves it into a new or existing Atlas organization. Until you claim the cluster, you can read and write its data but can't perform administrative operations, such as scaling the cluster, adding database users, or changing network access.

Atlas deploys all Ephemeral clusters to AWS `us-east-1` and allows connections from any IP address (`0.0.0.0/0`). To learn more about Ephemeral clusters, see [Create an Atlas Ephemeral Cluster](https://dochub.mongodb.org/core/create-ephemeral-cluster) in the MongoDB Atlas documentation.

Request body (application/vnd.atlas.preview+json): `CreateEphemeralClusterRequest`

| Response | Description | Body |
|---|---|---|
| 201 | Created | `EphemeralClusterCreated` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |
