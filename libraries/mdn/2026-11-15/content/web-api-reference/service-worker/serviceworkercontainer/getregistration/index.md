---
title: "ServiceWorkerContainer: getRegistration() method"
short-title: getRegistration()
slug: Web/API/ServiceWorkerContainer/getRegistration
page-type: web-api-instance-method
browser-compat: api.ServiceWorkerContainer.getRegistration
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The **`getRegistration()`** method of the
`ServiceWorkerContainer` interface gets a
`ServiceWorkerRegistration` object whose scope URL matches the provided
client URL. The method returns a `Promise` that resolves to
a `ServiceWorkerRegistration` or `undefined`.

## Syntax

```js-nolint
getRegistration()
getRegistration(clientURL)
```

### Parameters

- `clientURL` _(optional)_
  - : The registration whose scope matches this URL will be returned. Relative URLs are resolved with the current client as the base. If this parameter is not provided, the current client's URL will be used by default.

### Return value

A `Promise` that resolves to a `ServiceWorkerRegistration`
object or `undefined`.

## Examples

```js
navigator.serviceWorker.getRegistration("/app").then((registration) => {
  if (registration) {
    document.querySelector("#status").textContent =
      "ServiceWorkerRegistration found.";
  }
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ServiceWorkerContainer.getRegistration`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerContainer/getRegistration#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ServiceWorkerContainer.getRegistration`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerContainer/getRegistration#browser_compatibility>_
