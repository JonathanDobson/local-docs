---
title: "ServiceWorkerContainer: ready property"
short-title: ready
slug: Web/API/ServiceWorkerContainer/ready
page-type: web-api-instance-property
browser-compat: api.ServiceWorkerContainer.ready
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The **`ready`** read-only property of the `ServiceWorkerContainer` interface provides a way of delaying code execution until a service worker is active.

The property returns a `Promise` that will never reject, and which waits indefinitely until the `ServiceWorkerRegistration` associated with the current page has an `active` worker.
Once that condition is met, it resolves with the `ServiceWorkerRegistration`.

## Value

A `Promise` that will never reject, and which may eventually resolve with a `ServiceWorkerRegistration` when there is an active service worker.

## Examples

### Deferring code until there is an active service worker

```js
if ("serviceWorker" in navigator) {
  navigator.serviceWorker.ready.then((registration) => {
    console.log(`A service worker is active: ${registration.active}`);

    // At this point, you can call methods that require an active
    // service worker, like registration.pushManager.subscribe()
  });
} else {
  console.error("Service workers are not supported.");
}
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ServiceWorkerContainer.ready`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerContainer/ready#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ServiceWorkerContainer.ready`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerContainer/ready#browser_compatibility>_
