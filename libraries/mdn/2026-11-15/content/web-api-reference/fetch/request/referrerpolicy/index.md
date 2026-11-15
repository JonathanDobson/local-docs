---
title: "Request: referrerPolicy property"
short-title: referrerPolicy
slug: Web/API/Request/referrerPolicy
page-type: web-api-instance-property
browser-compat: api.Request.referrerPolicy
---

> **Note:** This feature is available in Web Workers.

The **`referrerPolicy`** read-only property of the
`Request` interface returns the referrer policy, which governs what
referrer information, sent in the `Referer` header, should be included
with the request.

## Value

A string representing the request's `referrerPolicy`. For
more information and possible values, see the `Referrer-Policy` HTTP
header page.

## Examples

In the following snippet, we create a new request using the
`Request()` constructor (for an image file in the same directory as
the script), then save the request referrer policy in a variable:

```js
const myRequest = new Request("flowers.jpg");
const myReferrer = myRequest.referrerPolicy; // returns "" by default
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Request.referrerPolicy`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Request/referrerPolicy#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Request.referrerPolicy`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Request/referrerPolicy#browser_compatibility>_

## See also

- [ServiceWorker API](/en-US/docs/Web/API/Service_Worker_API)
- [HTTP access control (CORS)](/en-US/docs/Web/HTTP/Guides/CORS)
- [HTTP](/en-US/docs/Web/HTTP)
