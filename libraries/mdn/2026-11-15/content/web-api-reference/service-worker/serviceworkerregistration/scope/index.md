---
title: "ServiceWorkerRegistration: scope property"
short-title: scope
slug: Web/API/ServiceWorkerRegistration/scope
page-type: web-api-instance-property
browser-compat: api.ServiceWorkerRegistration.scope
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The **`scope`** read-only property of the `ServiceWorkerRegistration` interface returns a string representing a URL that defines a service worker's registration scope; that is, the range of URLs a service worker can control. This is set using the `scope` parameter specified in the call to `ServiceWorkerContainer.register()` which registered the service worker.

## Value

Returns a string representing a URL that defines a service worker's registration scope.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ServiceWorkerRegistration.scope`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/scope#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ServiceWorkerRegistration.scope`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/scope#browser_compatibility>_

## See also

- [Using Service Workers](/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers)
- [Service workers basic code example](https://github.com/mdn/dom-examples/tree/main/service-worker/simple-service-worker)
- [Using web workers](/en-US/docs/Web/API/Web_Workers_API/Using_web_workers)
