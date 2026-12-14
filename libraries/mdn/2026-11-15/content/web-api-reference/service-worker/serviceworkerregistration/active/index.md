---
title: "ServiceWorkerRegistration: active property"
short-title: active
slug: Web/API/ServiceWorkerRegistration/active
page-type: web-api-instance-property
browser-compat: api.ServiceWorkerRegistration.active
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The **`active`** read-only property of the
`ServiceWorkerRegistration` interface returns a service worker whose
`ServiceWorker.state` is `activating` or `activated`.
This property is initially set to `null`.

An active worker controls a `Client` if the client's URL
falls within the scope of the registration (the `scope` option set when
`ServiceWorkerContainer.register` is first called.)

> [!NOTE]
> Once an active worker is `activating`, neither a
> runtime script error nor a force termination of the active worker prevents the active
> worker from getting `activated`.

## Value

A `ServiceWorker` object's property, if it is currently in an
`activating` or `activated` state.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ServiceWorkerRegistration.active`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/active#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ServiceWorkerRegistration.active`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/active#browser_compatibility>_

## See also

- [Using Service Workers](/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers)
- [Service workers basic code example](https://github.com/mdn/dom-examples/tree/main/service-worker/simple-service-worker)
- [Using web workers](/en-US/docs/Web/API/Web_Workers_API/Using_web_workers)
