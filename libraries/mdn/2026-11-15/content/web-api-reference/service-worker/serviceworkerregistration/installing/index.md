---
title: "ServiceWorkerRegistration: installing property"
short-title: installing
slug: Web/API/ServiceWorkerRegistration/installing
page-type: web-api-instance-property
browser-compat: api.ServiceWorkerRegistration.installing
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The **`installing`** read-only property of the
`ServiceWorkerRegistration` interface returns a service worker whose
`ServiceWorker.state` is `installing`. This property is
initially set to `null`.

## Value

A `ServiceWorker` object, if it is currently in an `installing`
state.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ServiceWorkerRegistration.installing`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/installing#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ServiceWorkerRegistration.installing`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/installing#browser_compatibility>_

## See also

- [Using Service Workers](/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers)
- [Service workers basic code example](https://github.com/mdn/dom-examples/tree/main/service-worker/simple-service-worker)
- [Using web workers](/en-US/docs/Web/API/Web_Workers_API/Using_web_workers)
