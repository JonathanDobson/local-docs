---
title: "Request: headers property"
short-title: headers
slug: Web/API/Request/headers
page-type: web-api-instance-property
browser-compat: api.Request.headers
---

> **Note:** This feature is available in Web Workers.

The **`headers`** read-only property of the
`Request` interface contains the `Headers` object associated
with the request.

## Value

A `Headers` object.

## Examples

In the following snippet, we create a new request using the
`Request()` constructor (for an image file in the same directory as
the script), then save the request headers in a variable:

```js
const myRequest = new Request("flowers.jpg");
const myHeaders = myRequest.headers; // Headers {}
```

To add a header to the `Headers` object we use
`Headers.append`; we then create a new `Request` along with a
2nd init parameter, passing headers in as an init option:

```js
const myHeaders = new Headers();
myHeaders.append("Content-Type", "image/jpeg");

const myInit = {
  method: "GET",
  headers: myHeaders,
  mode: "cors",
  cache: "default",
};

const myRequest = new Request("flowers.jpg", myInit);

const myContentType = myRequest.headers.get("Content-Type"); // returns 'image/jpeg'
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Request.headers`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Request/headers#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Request.headers`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Request/headers#browser_compatibility>_

## See also

- [ServiceWorker API](/en-US/docs/Web/API/Service_Worker_API)
- [HTTP access control (CORS)](/en-US/docs/Web/HTTP/Guides/CORS)
- [HTTP](/en-US/docs/Web/HTTP)
