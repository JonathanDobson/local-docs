---
title: "CacheStorage: delete() method"
short-title: delete()
slug: Web/API/CacheStorage/delete
page-type: web-api-instance-method
browser-compat: api.CacheStorage.delete
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The **`delete()`** method of the `CacheStorage` interface finds the `Cache` object matching the `cacheName`, and if found, deletes the `Cache` object and returns a `Promise` that resolves to `true`.
If no `Cache` object is found, it resolves to `false`.

You can access `CacheStorage` through the `Window.caches` property in windows or through the `WorkerGlobalScope.caches` property in workers.

## Syntax

```js-nolint
delete(cacheName)
```

### Parameters

- `cacheName`
  - : The name of the cache you want to delete.

### Return value

A `Promise` that resolves to `true` if the `Cache`
object is found and deleted, and `false` otherwise.

## Examples

In this code snippet we wait for an activate event, and then run a
`waitUntil()` block that clears up any old,
unused caches before a new service worker is activated. Here we have an array of cache
names we want to keep (`cachesToKeep`). We return the keys of the caches in
the `CacheStorage` object using `CacheStorage.keys`, then
check each key to see if it is in the array. If not, we delete it using
`delete()`.

```js
this.addEventListener("activate", (event) => {
  const cachesToKeep = ["v2"];

  event.waitUntil(
    caches.keys().then((keyList) =>
      Promise.all(
        keyList.map((key) => {
          if (!cachesToKeep.includes(key)) {
            return caches.delete(key);
          }
          return undefined;
        }),
      ),
    ),
  );
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.CacheStorage.delete`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/CacheStorage/delete#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.CacheStorage.delete`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/CacheStorage/delete#browser_compatibility>_

## See also

- [Using Service Workers](/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers)
- `Cache`
- `Window.caches` and `WorkerGlobalScope.caches`
