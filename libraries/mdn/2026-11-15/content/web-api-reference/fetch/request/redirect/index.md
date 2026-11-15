---
title: "Request: redirect property"
short-title: redirect
slug: Web/API/Request/redirect
page-type: web-api-instance-property
browser-compat: api.Request.redirect
---

> **Note:** This feature is available in Web Workers.

The **`redirect`** read-only property of the `Request` interface contains the mode for how redirects are handled.

## Value

A `RequestRedirect` enum value, which can be one of the following strings:

- `follow`
- `error`
- `manual`

If not specified when the request is created, it takes the default value of `follow`.

## Examples

In the following snippet, we create a new request using the `Request()` constructor (for an image file in the same directory as the script), then save the request `redirect` value in a variable:

```js
const myRequest = new Request("flowers.jpg");
const myCred = myRequest.redirect;
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Request.redirect`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Request/redirect#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Request.redirect`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Request/redirect#browser_compatibility>_

## See also

- [ServiceWorker API](/en-US/docs/Web/API/Service_Worker_API)
- [HTTP access control (CORS)](/en-US/docs/Web/HTTP/Guides/CORS)
- [HTTP](/en-US/docs/Web/HTTP)
