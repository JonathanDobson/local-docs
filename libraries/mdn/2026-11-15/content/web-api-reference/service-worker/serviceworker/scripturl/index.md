---
title: "ServiceWorker: scriptURL property"
short-title: scriptURL
slug: Web/API/ServiceWorker/scriptURL
page-type: web-api-instance-property
browser-compat: api.ServiceWorker.scriptURL
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The **`scriptURL`** read-only property of the `ServiceWorker` interface returns the `ServiceWorker` serialized script URL defined as part of [`ServiceWorkerRegistration`](/en-US/docs/Web/API/ServiceWorkerRegistration). Must be on the same origin as the document that registers the `ServiceWorker`.

## Value

A string.

## Examples

```js
const sw = navigator.serviceWorker.controller;
console.log(sw.scriptURL);
// https://example.com/scripts/service-worker.js
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ServiceWorker.scriptURL`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorker/scriptURL#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ServiceWorker.scriptURL`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorker/scriptURL#browser_compatibility>_
