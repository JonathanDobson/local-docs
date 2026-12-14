---
title: "NavigationPreloadManager: disable() method"
short-title: disable()
slug: Web/API/NavigationPreloadManager/disable
page-type: web-api-instance-method
browser-compat: api.NavigationPreloadManager.disable
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The **`disable()`** method of the `NavigationPreloadManager` interface halts the automatic preloading of service-worker-managed resources previously started using `enable()`
It returns a promise that resolves with `undefined`.

The method may be called in the service worker's `activate` event handler (before the `fetch` event handler can be called).

## Syntax

```js-nolint
disable()
```

### Parameters

None.

### Return value

A `Promise` that resolves with `undefined`.

### Exceptions

- `InvalidStateError` `DOMException`
  - : There is no active worker associated with the registration to which this `NavigationPreloadManager` belongs.

## Examples

The code below shows how to disable preloading, after first using `ServiceWorkerRegistration.navigationPreload` to test that it is supported.

```js
addEventListener("activate", (event) => {
  event.waitUntil(
    (async () => {
      if (self.registration.navigationPreload) {
        // Disable navigation preloads!
        await self.registration.navigationPreload.disable();
      }
    })(),
  );
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.NavigationPreloadManager.disable`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/NavigationPreloadManager/disable#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.NavigationPreloadManager.disable`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/NavigationPreloadManager/disable#browser_compatibility>_

## See also

- `NavigationPreloadManager.enable()`
