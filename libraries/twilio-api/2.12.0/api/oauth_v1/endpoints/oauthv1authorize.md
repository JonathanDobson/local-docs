# Twilio - Oauth 1.0.0 — OauthV1Authorize

## GET /v1/authorize

operationId: `FetchAuthorize`

Retrieves authorize uri

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ResponseType` | query | string |  | Response Type |
| `ClientId` | query | string |  | The Client Identifier |
| `RedirectUri` | query | string |  | The url to which response will be redirected to |
| `Scope` | query | string |  | The scope of the access request |
| `State` | query | string |  | An opaque value which can be used to maintain state between the request and callback |

| Response | Description | Body |
|---|---|---|
| 302 | Found | `oauth.v1.authorize` |
