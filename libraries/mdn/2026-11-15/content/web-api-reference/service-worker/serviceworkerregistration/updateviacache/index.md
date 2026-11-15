---
title: "ServiceWorkerRegistration: updateViaCache property"
short-title: updateViaCache
slug: Web/API/ServiceWorkerRegistration/updateViaCache
page-type: web-api-instance-property
browser-compat: api.ServiceWorkerRegistration.updateViaCache
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The **`updateViaCache`** read-only property of the `ServiceWorkerRegistration` interface returns the value of the setting used to determine the circumstances in which the browser will consult the HTTP cache when it tries to update the service worker or any scripts that are imported via `importScripts()`.

## Value

Returns one of the following values:

- `imports`, meaning the HTTP cache is not consulted for updates to the service worker script, but is consulted for scripts imported using `importScripts()`. This is the default value.
- `all`, meaning the HTTP cache is consulted for updates to the service worker script and for scripts imported using `importScripts()`.
- `none`, meaning the HTTP cache is never consulted.

## Examples

The following example shows the use of updateViaCache.

```js
if ("serviceWorker" in navigator) {
  navigator.serviceWorker
    .register("/service-worker.js", {
      updateViaCache: "none",
    })
    .then((registration) => {
      registration.addEventListener("updatefound", () => {
        // If updatefound is fired, it means that there's
        // a new service worker being installed.
        console.log(`Value of updateViaCache: ${registration.updateViaCache}`);
      });
    })
    .catch((error) => {
      console.error(`Service worker registration failed: ${error}`);
    });
}
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ServiceWorkerRegistration.updateViaCache`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/updateViaCache#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ServiceWorkerRegistration.updateViaCache`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/updateViaCache#browser_compatibility>_

## See also

- [Using Service Workers](/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers)
- [Service workers basic code example](https://github.com/mdn/dom-examples/tree/main/service-worker/simple-service-worker)
- [Using web workers](/en-US/docs/Web/API/Web_Workers_API/Using_web_workers)
