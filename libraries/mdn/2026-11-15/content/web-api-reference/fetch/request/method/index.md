---
title: "Request: method property"
short-title: method
slug: Web/API/Request/method
page-type: web-api-instance-property
browser-compat: api.Request.method
---

> **Note:** This feature is available in Web Workers.

The **`method`** read-only property of the
`Request` interface contains the request's method (`GET`,
`POST`, etc.)

## Value

A `String` indicating the method of the request.

## Examples

In the following snippet, we create a new request using the
`Request()` constructor (for an image file in the same directory as
the script), then save the method of the request in a variable:

```js
const myRequest = new Request("flowers.jpg");
const myMethod = myRequest.method; // GET
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Request.method`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Request/method#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Request.method`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Request/method#browser_compatibility>_

## See also

- [ServiceWorker API](/en-US/docs/Web/API/Service_Worker_API)
- [HTTP access control (CORS)](/en-US/docs/Web/HTTP/Guides/CORS)
- [HTTP](/en-US/docs/Web/HTTP)
