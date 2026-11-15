---
title: "ServiceWorkerRegistration: index property"
short-title: index
slug: Web/API/ServiceWorkerRegistration/index
page-type: web-api-instance-property
status:
  - experimental
browser-compat: api.ServiceWorkerRegistration.index
---

> **Experimental:** this is an experimental technology. Check browser compatibility before using it in production.

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The **`index`** read-only property of the
`ServiceWorkerRegistration` interface returns a reference to the
`ContentIndex` interface, which allows for indexing of offline content.

## Value

A `ContentIndex` object.

## Examples

You can access the property from either your main script or the registered service
worker.

Here is an example from the main script:

```js
// reference registration
const registration = await navigator.serviceWorker.ready;

// feature detection
if ("index" in registration) {
  // Content Index API functionality
  const contentIndex = registration.index;
}
```

From the [service worker](/en-US/docs/Web/API/ServiceWorker):

```js
// service worker script

const contentIndex = self.registration.index;
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ServiceWorkerRegistration.index`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/index#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ServiceWorkerRegistration.index`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/index#browser_compatibility>_

## See also

- [Content Index API](/en-US/docs/Web/API/Content_Index_API)
- [An introductory article on the Content Index API](https://developer.chrome.com/docs/capabilities/web-apis/content-indexing-api)
