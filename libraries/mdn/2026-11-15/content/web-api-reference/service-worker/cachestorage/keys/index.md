---
title: "CacheStorage: keys() method"
short-title: keys()
slug: Web/API/CacheStorage/keys
page-type: web-api-instance-method
browser-compat: api.CacheStorage.keys
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The **`keys()`** method of the `CacheStorage` interface returns a `Promise` that will resolve with an array containing strings corresponding to all of the named `Cache` objects tracked by the `CacheStorage` object in the order they were created.
Use this method to iterate over a list of all `Cache` objects.

You can access `CacheStorage` through the `Window.caches` property in windows or through the `WorkerGlobalScope.caches` property in workers.

## Syntax

```js-nolint
keys()
```

### Parameters

None.

### Return value

A `Promise` that resolves with an array of the `Cache` names inside the `CacheStorage` object.

## Examples

In this code snippet we wait for an `activate` event, and then run a `waitUntil()` block that clears up any old, unused caches before a new service worker is activated.
Here we have an allowlist containing the names of the caches we want to keep (`cacheAllowlist`).
We return the keys of the caches in the `CacheStorage` object using `keys()`, then check each key to see if it is in the allowlist.
If not, we delete it using `CacheStorage.delete()`.

```js
this.addEventListener("activate", (event) => {
  const cacheAllowlist = ["v2"];

  event.waitUntil(
    caches.keys().then((keyList) =>
      Promise.all(
        keyList.map((key) => {
          if (!cacheAllowlist.includes(key)) {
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

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.CacheStorage.keys`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/CacheStorage/keys#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.CacheStorage.keys`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/CacheStorage/keys#browser_compatibility>_

## See also

- [Using Service Workers](/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers)
- `Cache`
- `Window.caches` and `WorkerGlobalScope.caches`
