---
title: "Request: url property"
short-title: url
slug: Web/API/Request/url
page-type: web-api-instance-property
browser-compat: api.Request.url
---

> **Note:** This feature is available in Web Workers.

The **`url`** read-only property of the `Request`
interface contains the URL of the request.

## Value

A string indicating the URL of the request.

## Examples

In the following snippet, we create a new request using the
`Request()` constructor (for an image file in the same directory as
the script), then save the URL of the request in a variable:

```js
const myRequest = new Request("flowers.jpg");
const myURL = myRequest.url; // "https://github.com/mdn/dom-examples/tree/main/fetch/fetch-request/flowers.jpg"
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Request.url`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Request/url#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Request.url`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Request/url#browser_compatibility>_

## See also

- [ServiceWorker API](/en-US/docs/Web/API/Service_Worker_API)
- [HTTP access control (CORS)](/en-US/docs/Web/HTTP/Guides/CORS)
- [HTTP](/en-US/docs/Web/HTTP)
