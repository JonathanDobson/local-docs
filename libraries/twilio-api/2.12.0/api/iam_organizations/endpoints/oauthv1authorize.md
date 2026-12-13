# Organization Public API 1.0.0 — OauthV1Authorize

## GET /v1/authorize

operationId: `FetchAuthorize`

Retrieves authorize uri

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `response_type` | query | string |  | Response Type |
| `client_id` | query | string |  | The Client Identifier |
| `redirect_uri` | query | string |  | The url to which response will be redirected to |
| `scope` | query | string |  | The scope of the access request |
| `state` | query | string |  | An opaque value which can be used to maintain state between the request and callback |

| Response | Description | Body |
|---|---|---|
| 302 | Found | `oauth.v1.authorize` |
