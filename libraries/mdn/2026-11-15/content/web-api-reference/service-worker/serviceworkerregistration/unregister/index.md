---
title: "ServiceWorkerRegistration: unregister() method"
short-title: unregister()
slug: Web/API/ServiceWorkerRegistration/unregister
page-type: web-api-instance-method
browser-compat: api.ServiceWorkerRegistration.unregister
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The **`unregister()`** method of the
`ServiceWorkerRegistration` interface unregisters the service worker
registration and returns a `Promise`. The promise will resolve to
`false` if no registration was found, otherwise it resolves to
`true` irrespective of whether unregistration happened or not (it may not
unregister if someone else just called `ServiceWorkerContainer.register()`
with the same scope.) The service worker will finish any ongoing operations before it is
unregistered.

## Syntax

```js-nolint
unregister()
```

### Parameters

None.

### Return value

`Promise` resolves with a boolean indicating whether the service worker has
unregistered or not.

## Examples

The following simple example registers a service worker example, but then immediately
unregisters it again:

```js
if ("serviceWorker" in navigator) {
  navigator.serviceWorker
    .register("/sw.js", { scope: "/" })
    .then((registration) => {
      // registration worked
      console.log("Registration succeeded.");
      registration.unregister().then((boolean) => {
        // if boolean = true, unregister is successful
      });
    })
    .catch((error) => {
      // registration failed
      console.error(`Registration failed with ${error}`);
    });
}
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ServiceWorkerRegistration.unregister`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/unregister#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ServiceWorkerRegistration.unregister`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/unregister#browser_compatibility>_

## See also

- [Using Service Workers](/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers)
- [Service workers basic code example](https://github.com/mdn/dom-examples/tree/main/service-worker/simple-service-worker)
- [Using web workers](/en-US/docs/Web/API/Web_Workers_API/Using_web_workers)
