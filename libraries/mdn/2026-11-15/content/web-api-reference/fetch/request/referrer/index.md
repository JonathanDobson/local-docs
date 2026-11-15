---
title: "Request: referrer property"
short-title: referrer
slug: Web/API/Request/referrer
page-type: web-api-instance-property
browser-compat: api.Request.referrer
---

> **Note:** This feature is available in Web Workers.

The **`referrer`** read-only property of the
`Request` interface is set by the user agent to be the referrer of the
Request. (e.g., `client`, `no-referrer`, or a URL.)

> [!NOTE]
> If `referrer`'s value is `no-referrer`,
> it returns an empty string.

## Value

A string representing the request's referrer.

## Examples

In the following snippet, we create a new request using the
`Request()` constructor (for an image file in the same directory as
the script), then save the request referrer in a variable:

```js
const myRequest = new Request("flowers.jpg");
const myReferrer = myRequest.referrer; // returns "about:client" by default
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Request.referrer`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Request/referrer#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Request.referrer`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Request/referrer#browser_compatibility>_

## See also

- [ServiceWorker API](/en-US/docs/Web/API/Service_Worker_API)
- [HTTP access control (CORS)](/en-US/docs/Web/HTTP/Guides/CORS)
- [HTTP](/en-US/docs/Web/HTTP)
