---
title: "Request: clone() method"
short-title: clone()
slug: Web/API/Request/clone
page-type: web-api-instance-method
browser-compat: api.Request.clone
---

> **Note:** This feature is available in Web Workers.

The **`clone()`** method of the `Request` interface creates a copy of the current `Request` object.

Like the underlying `ReadableStream.tee` api,
the `body` of a cloned `Request`
will signal backpressure at the rate of the _faster_ consumer of the two bodies,
and unread data is enqueued internally on the slower consumed `body`
without any limit or backpressure.
Beware when you construct a `Request` from a stream and then `clone` it.

`clone()` throws a `TypeError` if the request body has already been used. In fact, the main reason `clone()` exists is to allow multiple uses of body objects (when they are one-use only.)

If you intend to modify the request, you may prefer the `Request` constructor.

## Syntax

```js-nolint
clone()
```

### Parameters

None.

### Return value

A `Request` object, which is an exact copy of the `Request` that `clone()` was called on.

## Examples

In the following snippet, we create a new request using the `Request()` constructor (for an image file in the same directory as the script), then clone the request.

```js
const myRequest = new Request("flowers.jpg");
const newRequest = myRequest.clone(); // a copy of the request is now stored in newRequest
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Request.clone`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Request/clone#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Request.clone`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Request/clone#browser_compatibility>_

## See also

- [Service Worker API](/en-US/docs/Web/API/Service_Worker_API)
- [HTTP access control (CORS)](/en-US/docs/Web/HTTP/Guides/CORS)
- [HTTP](/en-US/docs/Web/HTTP)
