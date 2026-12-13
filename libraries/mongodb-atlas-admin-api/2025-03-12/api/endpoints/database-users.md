# MongoDB Atlas Administration API 2.0 — Database Users

## GET /api/atlas/v2/groups/{groupId}/databaseUsers

operationId: `listGroupDatabaseUsers`

Return All Database Users in One Project

Returns all database users that belong to the specified project.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `includeCount` | query | boolean |  | Flag that indicates whether MongoDB Cloud calculates the total number of items for the response. When set to `false`, MongoDB Cloud may skip an additional count operation. The response may still include `totalCount` when the count is available without additional calculation. |
| `itemsPerPage` | query | integer |  | Number of items that the response returns per page. |
| `pageNum` | query | integer |  | Number of the page that displays the current set of the total objects that the response returns. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `PaginatedApiAtlasDatabaseUserView` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## POST /api/atlas/v2/groups/{groupId}/databaseUsers

operationId: `createGroupDatabaseUser`

Create One Database User in One Project

Creates one database user in the specified project. This MongoDB Cloud supports a default limit of 100 and a maximum of 900 database users per project. If you require more than 900 database users on a project, contact Support.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |

Request body (application/vnd.atlas.2023-01-01+json): `CloudDatabaseUser`

| Response | Description | Body |
|---|---|---|
| 201 | OK | `CloudDatabaseUser` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 409 | Conflict. (`conflict`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## GET /api/atlas/v2/groups/{groupId}/databaseUsers/{databaseName}/{username}

operationId: `getGroupDatabaseUser`

Return One Database User from One Project

Returns one database user that belong to the specified project.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `databaseName` | path | string | yes | The database against which the database user authenticates. Database users must provide both a username and authentication database to log into MongoDB. If the user authenticates with AWS IAM, x.509, LDAP, or OIDC Workload this value should be `$external`. If the user authenticates with SCRAM-SHA or OIDC Workforce, this value should be `admin`. |
| `username` | path | string | yes | Human-readable label that represents the user that authenticates to MongoDB. The format of this label depends on the method of authentication: \| Authentication Method \| Parameter Needed \| Parameter Value \| username Format \| \|---\|---\|---\|---\| \| AWS IAM \| `awsIAMType` \| `ROLE` \| <abbr title="Amazon Resource Name">ARN</abbr> \| \| AWS IAM \| `awsIAMType` \| `USER` \| <abbr title="Amazon Resource Name">ARN</abbr> \| \| x.509 \| `x509Type` \| `CUSTOMER` \| [RFC 2253](https://tools.ietf.org/html/2253) Distinguished Name \| \| x.509 \| `x509Type` \| `MANAGED` \| [RFC 2253](https://tools.ietf.org/html/2253) Distinguished Name \| \| LDAP \| `ldapAuthType` \| `USER` \| [RFC 2253](https://tools.ietf.org/html/2253) Distinguished Name \| \| LDAP \| `ldapAuthType` \| `GROUP` \| [RFC 2253](https://tools.ietf.org/html/2253) Distinguished Name \| \| OIDC Workforce or Workload \| `oidcAuthType` \| `IDP_GROUP` \| Atlas OIDC IdP ID (found in federation settings), followed by a '/', followed by a group identifier from the IdP's configured `groupsClaim`. Use when the IdP's `authorizationType` is `GROUP`. The groups claim can be a custom claim, such as `roles`. \| \| OIDC Workforce or Workload \| `oidcAuthType` \| `USER` \| Atlas OIDC IdP ID (found in federation settings), followed by a '/', followed by a user identifier from the IdP's configured `userClaim`. Use when the IdP's `authorizationType` is `USER`. \| \| SCRAM-SHA \| `awsIAMType`, `x509Type`, `ldapAuthType`, `oidcAuthType` \| `NONE` \| Alphanumeric string \| |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `CloudDatabaseUser` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## PATCH /api/atlas/v2/groups/{groupId}/databaseUsers/{databaseName}/{username}

operationId: `updateGroupDatabaseUser`

Update One Database User in One Project

Updates one database user that belongs to the specified project.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `databaseName` | path | string | yes | The database against which the database user authenticates. Database users must provide both a username and authentication database to log into MongoDB. If the user authenticates with AWS IAM, x.509, LDAP, or OIDC Workload this value should be `$external`. If the user authenticates with SCRAM-SHA or OIDC Workforce, this value should be `admin`. |
| `username` | path | string | yes | Human-readable label that represents the user that authenticates to MongoDB. The format of this label depends on the method of authentication: \| Authentication Method \| Parameter Needed \| Parameter Value \| username Format \| \|---\|---\|---\|---\| \| AWS IAM \| `awsIAMType` \| `ROLE` \| <abbr title="Amazon Resource Name">ARN</abbr> \| \| AWS IAM \| `awsIAMType` \| `USER` \| <abbr title="Amazon Resource Name">ARN</abbr> \| \| x.509 \| `x509Type` \| `CUSTOMER` \| [RFC 2253](https://tools.ietf.org/html/2253) Distinguished Name \| \| x.509 \| `x509Type` \| `MANAGED` \| [RFC 2253](https://tools.ietf.org/html/2253) Distinguished Name \| \| LDAP \| `ldapAuthType` \| `USER` \| [RFC 2253](https://tools.ietf.org/html/2253) Distinguished Name \| \| LDAP \| `ldapAuthType` \| `GROUP` \| [RFC 2253](https://tools.ietf.org/html/2253) Distinguished Name \| \| OIDC Workforce or Workload \| `oidcAuthType` \| `IDP_GROUP` \| Atlas OIDC IdP ID (found in federation settings), followed by a '/', followed by a group identifier from the IdP's configured `groupsClaim`. Use when the IdP's `authorizationType` is `GROUP`. The groups claim can be a custom claim, such as `roles`. \| \| OIDC Workforce or Workload \| `oidcAuthType` \| `USER` \| Atlas OIDC IdP ID (found in federation settings), followed by a '/', followed by a user identifier from the IdP's configured `userClaim`. Use when the IdP's `authorizationType` is `USER`. \| \| SCRAM-SHA \| `awsIAMType`, `x509Type`, `ldapAuthType`, `oidcAuthType` \| `NONE` \| Alphanumeric string \| |

Request body (application/vnd.atlas.2023-01-01+json): `CloudDatabaseUser`

| Response | Description | Body |
|---|---|---|
| 200 | OK | `CloudDatabaseUser` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 409 | Conflict. (`conflict`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## DELETE /api/atlas/v2/groups/{groupId}/databaseUsers/{databaseName}/{username}

operationId: `deleteGroupDatabaseUser`

Remove One Database User from One Project

Removes one database user from the specified project.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `databaseName` | path | string | yes | The database against which the database user authenticates. Database users must provide both a username and authentication database to log into MongoDB. If the user authenticates with AWS IAM, x.509, LDAP, or OIDC Workload this value should be `$external`. If the user authenticates with SCRAM-SHA or OIDC Workforce, this value should be `admin`. |
| `username` | path | string | yes | Human-readable label that represents the user that authenticates to MongoDB. The format of this label depends on the method of authentication: \| Authentication Method \| Parameter Needed \| Parameter Value \| username Format \| \|---\|---\|---\|---\| \| AWS IAM \| `awsIAMType` \| `ROLE` \| <abbr title="Amazon Resource Name">ARN</abbr> \| \| AWS IAM \| `awsIAMType` \| `USER` \| <abbr title="Amazon Resource Name">ARN</abbr> \| \| x.509 \| `x509Type` \| `CUSTOMER` \| [RFC 2253](https://tools.ietf.org/html/2253) Distinguished Name \| \| x.509 \| `x509Type` \| `MANAGED` \| [RFC 2253](https://tools.ietf.org/html/2253) Distinguished Name \| \| LDAP \| `ldapAuthType` \| `USER` \| [RFC 2253](https://tools.ietf.org/html/2253) Distinguished Name \| \| LDAP \| `ldapAuthType` \| `GROUP` \| [RFC 2253](https://tools.ietf.org/html/2253) Distinguished Name \| \| OIDC Workforce or Workload \| `oidcAuthType` \| `IDP_GROUP` \| Atlas OIDC IdP ID (found in federation settings), followed by a '/', followed by a group identifier from the IdP's configured `groupsClaim`. Use when the IdP's `authorizationType` is `GROUP`. The groups claim can be a custom claim, such as `roles`. \| \| OIDC Workforce or Workload \| `oidcAuthType` \| `USER` \| Atlas OIDC IdP ID (found in federation settings), followed by a '/', followed by a user identifier from the IdP's configured `userClaim`. Use when the IdP's `authorizationType` is `USER`. \| \| SCRAM-SHA \| `awsIAMType`, `x509Type`, `ldapAuthType`, `oidcAuthType` \| `NONE` \| Alphanumeric string \| |

| Response | Description | Body |
|---|---|---|
| 204 | No Content |  |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |
