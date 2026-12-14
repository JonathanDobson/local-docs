---
title: "ServiceWorker: error event"
short-title: error
slug: Web/API/ServiceWorker/error_event
page-type: web-api-event
browser-compat: api.ServiceWorker.error_event
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The `error` event fires whenever an error occurs in the service worker.

## Syntax

Use the event name in `addEventListener()`:

```js-nolint
addEventListener("error", (event) => { })
```

Alternatively, assign to the [event handler property](/en-US/docs/Web/API/Document_Object_Model/Events#using_onevent_properties) of the interface:

```js-nolint
onerror = (event) => { }
```

## Event type

A generic `Event`.

## Example

The following code snippet gets a handle to the `ServiceWorker` object via `ServiceWorkerRegistration.active` and sets up an `onerror` handler on the resulting object:

```js
// in the page being controlled
if (navigator.serviceWorker) {
  navigator.serviceWorker.register("service-worker.js");

  navigator.serviceWorker.ready.then((registration) => {
    registration.active.onerror = (event) => {
      console.log("An error occurred in the service worker!");
    };
  });
}
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ServiceWorker.error_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorker/error_event#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ServiceWorker.error_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorker/error_event#browser_compatibility>_
