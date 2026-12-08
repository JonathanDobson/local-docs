# MongoDB Atlas Administration API v2 reference

Reference for the **Atlas Administration API 2.0** (`https://cloud.mongodb.com/api/atlas/v2/...`),
the REST API for managing Atlas organizations, projects, clusters, users, networking,
backups and alerts. Generated from MongoDB's official OpenAPI spec in
`github.com/mongodb/openapi` (Apache-2.0), branch `main` at commit `3f4d563`, which
covers resource versions **2023-01-01 to 2025-03-12** (the folder is named after the
newest). The prose guides (setting up API access, Atlas CLI, Atlas Search) are in the
separate local-only **`mongodb-atlas`** set.

## Layout

| Path | What it holds |
|---|---|
| `api/endpoints/<tag>.md` | One page per API tag: every operation (method, path, operationId, parameters, request body schema for each resource version, responses). |
| `api/schemas.md` | Every schema (1,246) and its fields. Large: search it rather than read it. |
| `api/spec/v2.json` | The combined spec, unchanged: source of truth, all resource versions. |
| `api/spec/openapi-2025-03-12.json` | MongoDB's spec as of resource version 2025-03-12 only. |

## Where to look for…

| Task | File |
|---|---|
| Authentication (service accounts / OAuth 2.0 client credentials, or legacy HTTP Digest API keys) | `info.description` at the top of `api/spec/v2.json`; `api/endpoints/service-accounts.md`, `api/endpoints/programmatic-api-keys.md` |
| Create / list / update / delete clusters | `api/endpoints/clusters.md` |
| Flex clusters | `api/endpoints/flex-clusters.md` |
| Database users (create, change password, roles) | `api/endpoints/database-users.md`, `api/endpoints/custom-database-roles.md` |
| IP access list | `api/endpoints/project-ip-access-list.md` |
| Network peering and private endpoints | `api/endpoints/network-peering.md`, `api/endpoints/private-endpoint-services.md` |
| Projects (called *groups* in paths: `/groups/{groupId}`) | `api/endpoints/projects.md` |
| Organizations, teams, users | `api/endpoints/organizations.md`, `api/endpoints/teams.md`, `api/endpoints/mongodb-cloud-users.md` |
| Backups, snapshots, restores, export buckets | `api/endpoints/cloud-backups.md` |
| Alerts and alert configurations | `api/endpoints/alerts.md`, `api/endpoints/alert-configurations.md` |
| Logs and metrics, Performance Advisor | `api/endpoints/monitoring-and-logs.md`, `api/endpoints/performance-advisor.md` |
| Atlas Search / Vector Search indexes | `api/endpoints/atlas-search.md` |
| Stream Processing | `api/endpoints/streams.md` |
| Invoices and billing | `api/endpoints/invoices.md` |
| Field-level details of any request/response | `api/schemas.md` (search the schema name shown in the endpoint page) |

## Version notes

- **Resource versioning.** Each request selects a resource version with the
  `Accept` header `application/vnd.atlas.<YYYY-MM-DD>+json` (e.g.
  `vnd.atlas.2025-03-12`). The spec's versions are 2023-01-01, 2023-02-01,
  2023-10-01, 2023-11-15, 2024-05-30, 2024-08-05, 2024-10-23, 2024-11-13,
  2025-02-19 and 2025-03-12. Endpoint pages list one request/response schema per
  version: for `POST /groups/{groupId}/clusters`, `LegacyAtlasCluster` (2023-01-01),
  `AdvancedClusterDescription` (2023-02-01) and `ClusterDescription20240805` (later).
- The spec says **service accounts are the recommended authentication method** and
  API keys a legacy option; tokens come from `POST https://cloud.mongodb.com/api/oauth/token`
  and are valid for 1 hour.
- Serverless instance endpoints are marked **DEPRECATED** in
  `api/endpoints/serverless-instances.md`.

## Search tips

- Atlas paths say **group** for project: `groupId` is the project ID.
- List endpoints page with `pageNum` and `itemsPerPage`; `envelope=true` wraps the
  response for clients that can't read status codes.
- Search by operationId (`createCluster`, `listOrgs`) or by path fragment
  (`/accessList`, `/databaseUsers`).
