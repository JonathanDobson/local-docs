---
title: "CacheStorage: open() method"
short-title: open()
slug: Web/API/CacheStorage/open
page-type: web-api-instance-method
browser-compat: api.CacheStorage.open
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The **`open()`** method of the
`CacheStorage` interface returns a `Promise` that resolves to
the `Cache` object matching the `cacheName`.

You can access `CacheStorage` through the `Window.caches` property in windows or through the `WorkerGlobalScope.caches` property in workers.

> [!NOTE]
> If the specified `Cache` does not exist, a new
> cache is created with that `cacheName` and a `Promise` that
> resolves to this new `Cache` object is returned.

## Syntax

```js-nolint
open(cacheName)
```

### Parameters

- `cacheName`
  - : The name of the cache you want to open.

### Return value

A `Promise` that resolves to the requested `Cache` object.

## Examples

This example is from the MDN [simple service worker example](https://github.com/mdn/dom-examples/tree/main/service-worker/simple-service-worker) (see [simple service worker running live](https://bncb2v.csb.app/)).
Here we wait for an `InstallEvent` to fire, then runs
`waitUntil()` to handle the install process for
the app. This consists of calling `CacheStorage.open()` to create a new
cache, then using `Cache.addAll()` to add a series of assets to it.

```js
self.addEventListener("install", (event) => {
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
          "/gallery/bountyHunters.jpg",
          "/gallery/myLittleVader.jpg",
          "/gallery/snowTroopers.jpg",
        ]),
      ),
  );
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.CacheStorage.open`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/CacheStorage/open#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.CacheStorage.open`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/CacheStorage/open#browser_compatibility>_

## See also

- [Using Service Workers](/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers)
- `Cache`
- `Window.caches` and `WorkerGlobalScope.caches`
