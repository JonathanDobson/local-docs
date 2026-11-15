---
title: "ServiceWorkerGlobalScope: skipWaiting() method"
short-title: skipWaiting()
slug: Web/API/ServiceWorkerGlobalScope/skipWaiting
page-type: web-api-instance-method
browser-compat: api.ServiceWorkerGlobalScope.skipWaiting
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is only available in Service Workers.

The **`skipWaiting()`** method of the `ServiceWorkerGlobalScope` interface forces the waiting service worker to become the active service worker.

Use this method with `Clients.claim()` to ensure that updates to the underlying service worker take effect immediately for both the current client and all other active clients.

## Syntax

```js-nolint
skipWaiting()
```

### Parameters

None.

### Return value

A `Promise` that resolves with `undefined` after trying to activate the newly installed service worker.

## Examples

While `self.skipWaiting()` can be called at any point during the service worker's execution, it will only have an effect if there's a newly installed service worker that might otherwise remain in the `waiting` state. Therefore, it's common to call `self.skipWaiting()` from inside of an `InstallEvent` handler.

The following example causes a newly installed service worker to progress into the `activating` state, regardless of whether there is already an active service worker.

```js
self.addEventListener("install", (event) => {
  // The promise that skipWaiting() returns can be safely ignored.
  self.skipWaiting();

  // Perform any other actions required for your
  // service worker to install, potentially inside
  // of event.waitUntil();
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ServiceWorkerGlobalScope.skipWaiting`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/skipWaiting#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ServiceWorkerGlobalScope.skipWaiting`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/skipWaiting#browser_compatibility>_

## See also

- [Using Service Workers](/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers)
- [Service workers basic code example](https://github.com/mdn/dom-examples/tree/main/service-worker/simple-service-worker)
- `Clients.claim()`
- [Using web workers](/en-US/docs/Web/API/Web_Workers_API/Using_web_workers)
