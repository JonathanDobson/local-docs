---
title: "CacheStorage: has() method"
short-title: has()
slug: Web/API/CacheStorage/has
page-type: web-api-instance-method
browser-compat: api.CacheStorage.has
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The **`has()`** method of the `CacheStorage`
interface returns a `Promise` that resolves to `true` if a
`Cache` object matches the `cacheName`.

You can access `CacheStorage` through the `Window.caches` property in windows or through the `WorkerGlobalScope.caches` property in workers.

## Syntax

```js-nolint
has(cacheName)
```

### Parameters

- `cacheName`
  - : A string representing the name of the `Cache` object you are looking for in the `CacheStorage`.

### Return value

A `Promise` that resolves to `true` if the cache exists or
`false` if not.

## Examples

The following example first checks whether a cache called 'v1' exists. If so, we add a
list of assets to it. If not then we run some kind of cache set-up function.

```js
caches
  .has("v1")
  .then((hasCache) => {
    if (!hasCache) {
      someCacheSetupFunction();
    } else {
      caches.open("v1").then((cache) => cache.addAll(myAssets));
    }
  })
  .catch(() => {
    // Handle exception here.
  });
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.CacheStorage.has`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/CacheStorage/has#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.CacheStorage.has`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/CacheStorage/has#browser_compatibility>_

## See also

- [Using Service Workers](/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers)
- `Cache`
- `Window.caches` and `WorkerGlobalScope.caches`
