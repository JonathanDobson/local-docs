---
title: "ServiceWorkerRegistration: backgroundFetch property"
short-title: backgroundFetch
slug: Web/API/ServiceWorkerRegistration/backgroundFetch
page-type: web-api-instance-property
status:
  - experimental
browser-compat: api.ServiceWorkerRegistration.backgroundFetch
---

> **Experimental:** this is an experimental technology. Check browser compatibility before using it in production.

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The **`backgroundFetch`** read-only property of the
`ServiceWorkerRegistration` interface returns a reference to a
`BackgroundFetchManager` object, which can be used to initiate background fetch operations.

## Value

A `BackgroundFetchManager` object.

## Examples

### Initiating a background fetch

The following code accesses the `backgroundFetch` property and uses it to initiate a background fetch operation.

```js
// main.js
async function requestBackgroundFetch(movieData) {
  const swRegistration = await navigator.serviceWorker.ready;
  const fetchRegistration = await swRegistration.backgroundFetch.fetch(
    "download-movie",
    ["/my-movie-part-1.webm", "/my-movie-part-2.webm"],
    {
      icons: movieIcons,
      title: "Downloading my movie",
      downloadTotal: 60 * 1024 * 1024,
      label: "Downloading a show",
    },
  );
  // …
}
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ServiceWorkerRegistration.backgroundFetch`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/backgroundFetch#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ServiceWorkerRegistration.backgroundFetch`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/backgroundFetch#browser_compatibility>_
