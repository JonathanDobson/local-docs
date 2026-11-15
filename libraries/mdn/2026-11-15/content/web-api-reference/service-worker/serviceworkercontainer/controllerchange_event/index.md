---
title: "ServiceWorkerContainer: controllerchange event"
short-title: controllerchange
slug: Web/API/ServiceWorkerContainer/controllerchange_event
page-type: web-api-event
browser-compat: api.ServiceWorkerContainer.controllerchange_event
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The **`controllerchange`** event of the `ServiceWorkerContainer` interface fires when the document's associated `ServiceWorkerRegistration` acquires a new `active` worker.

## Syntax

Use the event name in `addEventListener()`:

```js-nolint
addEventListener("controllerchange", (event) => { })
```

Alternatively, assign to the [event handler property](/en-US/docs/Web/API/Document_Object_Model/Events#using_onevent_properties) of the interface:

```js-nolint
oncontrollerchange = (event) => { }
```

## Event type

A generic `Event`.

## Example

```js
navigator.serviceWorker.addEventListener("controllerchange", () => {
  console.log("The controller of current browsing context has changed.");
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ServiceWorkerContainer.controllerchange_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerContainer/controllerchange_event#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ServiceWorkerContainer.controllerchange_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerContainer/controllerchange_event#browser_compatibility>_
