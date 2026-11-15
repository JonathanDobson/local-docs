---
title: "Cache: add() method"
short-title: add()
slug: Web/API/Cache/add
page-type: web-api-instance-method
browser-compat: api.Cache.add
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The **`add()`** method of the `Cache` interface takes a URL, retrieves it, and adds the resulting response object to the given cache.

The `add()` method is functionally equivalent to the following:

```js
fetch(url).then((response) => {
  if (!response.ok) {
    throw new TypeError("bad response status");
  }
  return cache.put(url, response);
});
```

For more complex operations, you'll need to use `Cache.put()` directly.

> [!NOTE]
> `add()` will overwrite any key/value pair previously stored in the cache that matches the request.

## Syntax

```js-nolint
add(request)
```

### Parameters

- `request`
  - : A request for the resource you want to add to the cache. This can be a `Request` object or a URL.

    This parameter is used as a parameter to the `Request()` constructor, so URLs follow the same rules as for that constructor. In particular, URLs may be relative to the base URL, which is the document's `baseURI` in a window context, or `WorkerGlobalScope.location` in a worker context.

### Return value

A `Promise` that resolves with `undefined`.

### Exceptions

- `TypeError`
  - : The URL scheme is not `http` or `https`.

    The Response status is not in the 200 range (i.e., not a successful response.) This occurs if the request does not return successfully, but also if the request is a _cross-origin no-cors_ request (in which case the reported status is always 0.)

## Examples

This code block waits for an `InstallEvent` to fire, then calls `waitUntil()` to handle the install process for the app. This consists of calling `CacheStorage.open` to create a new cache, then using `Cache.add` to add an asset to it.

```js
this.addEventListener("install", (event) => {
  event.waitUntil(caches.open("v1").then((cache) => cache.add("/index.html")));
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Cache.add`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Cache/add#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Cache.add`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Cache/add#browser_compatibility>_

## See also

- [Using Service Workers](/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers)
- `Cache`
- `Window.caches` and `WorkerGlobalScope.caches`
