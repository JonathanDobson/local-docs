# MongoDB Atlas Administration API 2.0 — Federated Authentication

## DELETE /api/atlas/v2/federationSettings/{federationSettingsId}

operationId: `deleteFederationSetting`

Delete One Federation Settings Instance

Deletes the federation settings instance and all associated data, including identity providers and domains. To use this resource, the requesting Service Account or API Key must have the Organization Owner role in the last remaining connected organization. **Note**: requests to this resource will fail if there is more than one connected organization in the federation.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `federationSettingsId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your federation. |

| Response | Description | Body |
|---|---|---|
| 204 | No Content |  |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## GET /api/atlas/v2/federationSettings/{federationSettingsId}/connectedOrgConfigs

operationId: `listFederationSettingConnectedOrgConfigs`

Return All Organization Configurations from One Federation

Returns all connected organization configurations in the specified federation. To use this resource, the requesting Service Account or API Key must have the Organization Owner role in one of the connected organizations.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `federationSettingsId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your federation. |
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `itemsPerPage` | query | integer |  | Number of items that the response returns per page. |
| `pageNum` | query | integer |  | Number of the page that displays the current set of the total objects that the response returns. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `PaginatedConnectedOrgConfigsView` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## GET /api/atlas/v2/federationSettings/{federationSettingsId}/connectedOrgConfigs/{orgId}

operationId: `getFederationSettingConnectedOrgConfig`

Return One Organization Configuration from One Federation

Returns the specified connected organization configuration from the specified federation. To use this resource, the requesting Service Account or API Key must have the Organization Owner role in the connected organization.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `federationSettingsId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your federation. |
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `orgId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the connected organization configuration to return. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ConnectedOrgConfig` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## PATCH /api/atlas/v2/federationSettings/{federationSettingsId}/connectedOrgConfigs/{orgId}

operationId: `updateFederationSettingConnectedOrgConfig`

Update One Organization Configuration in One Federation

Updates one connected organization configuration from the specified federation.

**Note** If the organization configuration has no associated identity provider, you can't use this resource to update role mappings or post authorization role grants.  

**Note**: The `domainRestrictionEnabled` field defaults to false if not provided in the request. 

**Note**: If the `identityProviderId` field is not provided, you will disconnect the organization and the identity provider. 

**Note**: Currently connected data access identity providers missing from the `dataAccessIdentityProviderIds` field will be disconnected.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `federationSettingsId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your federation. |
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `orgId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the connected organization configuration to update. |

Request body (application/vnd.atlas.2023-01-01+json): `ConnectedOrgConfig`

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ConnectedOrgConfig` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## DELETE /api/atlas/v2/federationSettings/{federationSettingsId}/connectedOrgConfigs/{orgId}

operationId: `removeFederationSettingConnectedOrgConfig`

Remove One Organization Configuration from One Federation

Removes one connected organization configuration from the specified federation. Note: This request fails if only one connected organization exists in the federation.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `federationSettingsId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your federation. |
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `orgId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the connected organization configuration to remove. |

| Response | Description | Body |
|---|---|---|
| 204 | No Content |  |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## GET /api/atlas/v2/federationSettings/{federationSettingsId}/connectedOrgConfigs/{orgId}/roleMappings

operationId: `listFederationSettingConnectedOrgConfigRoleMappings`

Return All Role Mappings from One Organization

Returns all role mappings from the specified organization in the specified federation.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `federationSettingsId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your federation. |
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `orgId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the organization that contains your projects. Use the [`/orgs`](#tag/Organizations/operation/listOrganizations) endpoint to retrieve all organizations to which the authenticated user has access. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `PaginatedRoleMappingView` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## POST /api/atlas/v2/federationSettings/{federationSettingsId}/connectedOrgConfigs/{orgId}/roleMappings

operationId: `createFederationSettingConnectedOrgConfigRoleMapping`

Create One Role Mapping in One Organization Configuration

Adds one role mapping to the specified organization in the specified federation.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `federationSettingsId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your federation. |
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `orgId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the organization that contains your projects. Use the [`/orgs`](#tag/Organizations/operation/listOrganizations) endpoint to retrieve all organizations to which the authenticated user has access. |

Request body (application/vnd.atlas.2023-01-01+json): `AuthFederationRoleMapping`

| Response | Description | Body |
|---|---|---|
| 200 | OK | `AuthFederationRoleMapping` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## GET /api/atlas/v2/federationSettings/{federationSettingsId}/connectedOrgConfigs/{orgId}/roleMappings/{id}

operationId: `getFederationSettingConnectedOrgConfigRoleMapping`

Return One Role Mapping from One Organization

Returns one role mapping from the specified organization in the specified federation.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `federationSettingsId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your federation. |
| `id` | path | string | yes | Unique 24-hexadecimal digit string that identifies the role mapping that you want to return. |
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `orgId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the organization that contains your projects. Use the [`/orgs`](#tag/Organizations/operation/listOrganizations) endpoint to retrieve all organizations to which the authenticated user has access. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `AuthFederationRoleMapping` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## PUT /api/atlas/v2/federationSettings/{federationSettingsId}/connectedOrgConfigs/{orgId}/roleMappings/{id}

operationId: `updateFederationSettingConnectedOrgConfigRoleMapping`

Update One Role Mapping in One Organization

Updates one role mapping in the specified organization in the specified federation.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `federationSettingsId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your federation. |
| `id` | path | string | yes | Unique 24-hexadecimal digit string that identifies the role mapping that you want to update. |
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `orgId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the organization that contains your projects. Use the [`/orgs`](#tag/Organizations/operation/listOrganizations) endpoint to retrieve all organizations to which the authenticated user has access. |

Request body (application/vnd.atlas.2023-01-01+json): `AuthFederationRoleMapping`

| Response | Description | Body |
|---|---|---|
| 200 | OK | `AuthFederationRoleMapping` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## DELETE /api/atlas/v2/federationSettings/{federationSettingsId}/connectedOrgConfigs/{orgId}/roleMappings/{id}

operationId: `deleteFederationSettingConnectedOrgConfigRoleMapping`

Remove One Role Mapping from One Organization

Removes one role mapping in the specified organization from the specified federation.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `federationSettingsId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your federation. |
| `id` | path | string | yes | Unique 24-hexadecimal digit string that identifies the role mapping that you want to remove. |
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `orgId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the organization that contains your projects. Use the [`/orgs`](#tag/Organizations/operation/listOrganizations) endpoint to retrieve all organizations to which the authenticated user has access. |

| Response | Description | Body |
|---|---|---|
| 204 | No Content |  |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## GET /api/atlas/v2/federationSettings/{federationSettingsId}/identityProviders

operationId: `listFederationSettingIdentityProviders`

Return All Identity Providers in One Federation

Returns all identity providers with the provided protocol and type in the specified federation. If no protocol is specified, only SAML identity providers will be returned. If no `idpType` is specified, only WORKFORCE identity providers will be returned. To use this resource, the requesting Service Account or API Key must have the Organization Owner role in one of the connected organizations.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `federationSettingsId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your federation. |
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `itemsPerPage` | query | integer |  | Number of items that the response returns per page. |
| `pageNum` | query | integer |  | Number of the page that displays the current set of the total objects that the response returns. |
| `protocol` | query | array of string enum: SAML, OIDC |  | The protocols of the target identity providers. |
| `idpType` | query | array of string enum: WORKFORCE, WORKLOAD |  | The types of the target identity providers. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `PaginatedFederationIdentityProvider` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## POST /api/atlas/v2/federationSettings/{federationSettingsId}/identityProviders

operationId: `createFederationSettingIdentityProvider`

Create One Identity Provider

Creates one identity provider within the specified federation. To use this resource, the requesting Service Account or API Key must have the Organization Owner role in one of the connected organizations.

**Note**: This resource only supports the creation of OIDC identity providers.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `federationSettingsId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your federation. |
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |

Request body (application/vnd.atlas.2023-11-15+json): `FederationOidcIdentityProviderUpdate`

| Response | Description | Body |
|---|---|---|
| 200 | OK | `FederationOidcIdentityProvider` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## GET /api/atlas/v2/federationSettings/{federationSettingsId}/identityProviders/{identityProviderId}

operationId: `getFederationSettingIdentityProvider`

Return One Identity Provider by ID

Returns one identity provider in the specified federation by the identity provider's id. To use this resource, the requesting Service Account or API Key must have the Organization Owner role in one of the connected organizations.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `federationSettingsId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your federation. |
| `identityProviderId` | path | string | yes | Unique string that identifies the identity provider to connect. If using an API version before 11-15-2023, use the legacy 20-hexadecimal digit id. This id can be found within the Federation Management Console > Identity Providers tab by clicking the info icon in the IdP ID row of a configured identity provider. For all other versions, use the 24-hexadecimal digit id. |
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `FederationSamlIdentityProvider`, `FederationIdentityProvider` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## PATCH /api/atlas/v2/federationSettings/{federationSettingsId}/identityProviders/{identityProviderId}

operationId: `updateFederationSettingIdentityProvider`

Update One Identity Provider

Updates one identity provider in the specified federation. To use this resource, the requesting Service Account or API Key must have the Organization Owner role in one of the connected organizations.

**Note**: Changing authorization types and/or updating authorization claims can prevent current users and/or groups from accessing the database.

**Note**: When deactivating a SAML identity provider connected to an organization, the requesting Service Account or API key must have the Organization Owner role for the organization. If the identity provider is connected to multiple organizations, the request will fail.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `federationSettingsId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your federation. |
| `identityProviderId` | path | string | yes | Unique string that identifies the identity provider to connect. If using an API version before 11-15-2023, use the legacy 20-hexadecimal digit id. This id can be found within the Federation Management Console > Identity Providers tab by clicking the info icon in the IdP ID row of a configured identity provider. For all other versions, use the 24-hexadecimal digit id. |
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |

Request body (application/vnd.atlas.2023-01-01+json): `FederationSamlIdentityProviderUpdate`

Request body (application/vnd.atlas.2023-11-15+json): `FederationIdentityProviderUpdate`

| Response | Description | Body |
|---|---|---|
| 200 | OK | `FederationSamlIdentityProvider`, `FederationIdentityProvider` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 405 | Method Not Allowed. (`methodNotAllowed`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## DELETE /api/atlas/v2/federationSettings/{federationSettingsId}/identityProviders/{identityProviderId}

operationId: `deleteFederationSettingIdentityProvider`

Delete One Identity Provider

Deletes one identity provider in the specified federation. To use this resource, the requesting Service Account or API Key must have the Organization Owner role for the connected organization. 

**Note**: Requests to this resource will fail if the identity provider is connected to more than one organization or is connected to an organization unowned by the requesting Service Account or API key. Before deleting an identity provider, confirm that no organization in your federation uses this identity provider.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `federationSettingsId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your federation. |
| `identityProviderId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the identity provider to connect. |
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |

| Response | Description | Body |
|---|---|---|
| 204 | No Response |  |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## DELETE /api/atlas/v2/federationSettings/{federationSettingsId}/identityProviders/{identityProviderId}/jwks

operationId: `revokeFederationSettingIdentityProviderJwks`

Revoke JWKS from One OIDC Identity Provider

Revokes the JWKS tokens from the requested OIDC identity provider. To use this resource, the requesting Service Account or API Key must have the Organization Owner role in one of the connected organizations. 

**Note**: Revoking your JWKS tokens immediately refreshes your IdP public keys from all your Atlas clusters, invalidating previously signed access tokens and logging out all users. You may need to restart your MongoDB clients. All organizations connected to the identity provider will be affected.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `federationSettingsId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your federation. |
| `identityProviderId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the identity provider to connect. |
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |

| Response | Description | Body |
|---|---|---|
| 204 | No Response |  |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## GET /api/atlas/v2/federationSettings/{federationSettingsId}/identityProviders/{identityProviderId}/metadata.xml

operationId: `getFederationSettingIdentityProviderMetadata`

Return Metadata of One Identity Provider

Returns the metadata of one identity provider in the specified federation. To use this resource, the requesting Service Account or API Key must have the Organization Owner role in one of the connected organizations.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `federationSettingsId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your federation. |
| `identityProviderId` | path | string | yes | Legacy 20-hexadecimal digit string that identifies the identity provider. This id can be found within the Federation Management Console > Identity Providers tab by clicking the info icon in the IdP ID row of a configured identity provider. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | string |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 405 | Method Not Allowed. (`methodNotAllowed`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## GET /api/atlas/v2/orgs/{orgId}/federationSettings

operationId: `getOrgFederationSettings`

Return Federation Settings for One Organization

Returns information about the federation settings for the specified organization.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `orgId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the organization that contains your projects. Use the [`/orgs`](#tag/Organizations/operation/listOrganizations) endpoint to retrieve all organizations to which the authenticated user has access. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `OrgFederationSettings` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |
