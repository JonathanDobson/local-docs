---
title: "Cache: addAll() method"
short-title: addAll()
slug: Web/API/Cache/addAll
page-type: web-api-instance-method
browser-compat: api.Cache.addAll
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The **`addAll()`** method of the `Cache` interface takes an array of URLs, retrieves them, and adds the resulting response objects to the given cache. The request objects created during retrieval become keys to the stored response operations.

> [!NOTE]
> `addAll()` will overwrite any key/value pairs
> previously stored in the cache that match the request, but will fail if a
> resulting `put()` operation would overwrite a previous cache entry stored by the same `addAll()` method.

## Syntax

```js-nolint
addAll(requests)
```

### Parameters

- `requests`
  - : An array of requests for the resources you want to add to the cache. These can be `Request` objects or URLs.

    These requests are used as parameters to the `Request()` constructor, so URLs follow the same rules as for that constructor. In particular, URLs may be relative to the base URL, which is the document's `baseURI` in a window context, or `WorkerGlobalScope.location` in a worker context.

### Return value

A `Promise` that resolves with `undefined`.

### Exceptions

- `TypeError`
  - : The URL scheme is not `http` or `https`.

    The Response status is not in the 200 range (i.e., not a successful response.) This occurs if the request does not return successfully, but also if the request is a _cross-origin no-cors_ request (in which case the reported status is always 0.)

## Examples

This code block waits for an `InstallEvent` to fire, then runs
`waitUntil()` to handle the install process for
the app. This consists of calling `CacheStorage.open` to create a new
cache, then using `addAll()` to add a series of assets to it.

```js
this.addEventListener("install", (event) => {
  event.waitUntil(
    caches
      .open("v1")
      .then((cache) =>
        cache.addAll([
          "/",
          "/index.html",
          "/style.css",
          "/app.js",
          "/image-list.js",
          "/star-wars-logo.jpg",
          "/gallery/",
          "/gallery/bountyHunters.jpg",
          "/gallery/myLittleVader.jpg",
          "/gallery/snowTroopers.jpg",
        ]),
      ),
  );
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Cache.addAll`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Cache/addAll#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Cache.addAll`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Cache/addAll#browser_compatibility>_

## See also

- [Using Service Workers](/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers)
- `Cache`
- `Window.caches` and `WorkerGlobalScope.caches`
