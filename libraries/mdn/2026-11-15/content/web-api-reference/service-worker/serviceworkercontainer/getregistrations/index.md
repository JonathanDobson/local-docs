---
title: "ServiceWorkerContainer: getRegistrations() method"
short-title: getRegistrations()
slug: Web/API/ServiceWorkerContainer/getRegistrations
page-type: web-api-instance-method
browser-compat: api.ServiceWorkerContainer.getRegistrations
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The **`getRegistrations()`** method of the
`ServiceWorkerContainer` interface gets all
`ServiceWorkerRegistration`s associated with a
`ServiceWorkerContainer`, in an array. The method returns a
`Promise` that resolves to an array of
`ServiceWorkerRegistration`.

## Syntax

```js-nolint
getRegistrations()
```

### Parameters

None.

### Return value

A `Promise` that resolves to an array of
`ServiceWorkerRegistration` objects.

## Examples

```js
navigator.serviceWorker.getRegistrations().then((registrations) => {
  document.querySelector("#status").textContent =
    "ServiceWorkerRegistrations found.";
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ServiceWorkerContainer.getRegistrations`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerContainer/getRegistrations#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ServiceWorkerContainer.getRegistrations`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerContainer/getRegistrations#browser_compatibility>_
