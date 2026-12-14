---
title: "ServiceWorkerRegistration: updatefound event"
short-title: updatefound
slug: Web/API/ServiceWorkerRegistration/updatefound_event
page-type: web-api-event
browser-compat: api.ServiceWorkerRegistration.updatefound_event
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The **`updatefound`** event of the
`ServiceWorkerRegistration` interface is fired any time the `ServiceWorkerRegistration.installing` property acquires a new service worker.

## Syntax

Use the event name in `addEventListener()`:

```js-nolint
addEventListener("updatefound", (event) => { })
```

Alternatively, assign to the [event handler property](/en-US/docs/Web/API/Document_Object_Model/Events#using_onevent_properties) of the interface:

```js-nolint
onupdatefound = (event) => { }
```

## Event type

A generic `Event`.

## Examples

```js
const registration = await navigator.serviceWorker.getRegistration();
if (registration) {
  registration.addEventListener("updatefound", () => {
    console.log("Service Worker update found!");
  });
}
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ServiceWorkerRegistration.updatefound_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/updatefound_event#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ServiceWorkerRegistration.updatefound_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/updatefound_event#browser_compatibility>_

## See also

- [Using Service Workers](/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers)
