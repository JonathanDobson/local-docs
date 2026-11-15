---
title: "NavigationPreloadManager: enable() method"
short-title: enable()
slug: Web/API/NavigationPreloadManager/enable
page-type: web-api-instance-method
browser-compat: api.NavigationPreloadManager.enable
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The **`enable()`** method of the `NavigationPreloadManager` interface is used to enable preloading of resources managed by the service worker.
It returns a promise that resolves with `undefined`.

The method should be called in the service worker's `activate` event handler, which ensures it is called before any `fetch` event handler can fire.

## Syntax

```js-nolint
enable()
```

### Parameters

None.

### Return value

A `Promise` that resolves with `undefined`.

### Exceptions

- `InvalidStateError` `DOMException`
  - : There is no active worker associated with the registration to which this `NavigationPreloadManager` belongs.

## Examples

The code below shows how to enable preloading, after first using `ServiceWorkerRegistration.navigationPreload` to test that it is supported.

```js
addEventListener("activate", (event) => {
  event.waitUntil(
    (async () => {
      if (self.registration.navigationPreload) {
        // Enable navigation preloads!
        await self.registration.navigationPreload.enable();
      }
    })(),
  );
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.NavigationPreloadManager.enable`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/NavigationPreloadManager/enable#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.NavigationPreloadManager.enable`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/NavigationPreloadManager/enable#browser_compatibility>_

## See also

- `NavigationPreloadManager.disable()`
