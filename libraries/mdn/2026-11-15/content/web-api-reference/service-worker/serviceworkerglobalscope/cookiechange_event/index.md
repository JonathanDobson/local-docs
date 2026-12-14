---
title: "ServiceWorkerGlobalScope: cookiechange event"
short-title: cookiechange
slug: Web/API/ServiceWorkerGlobalScope/cookiechange_event
page-type: web-api-event
browser-compat: api.ServiceWorkerGlobalScope.cookiechange_event
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is only available in Service Workers.

The **`cookiechange`** event of the `ServiceWorkerGlobalScope` interface is fired when a cookie change occurs that matches the service worker's cookie change subscription list.

This event is not cancelable and does not bubble.

## Syntax

Use the event name in `addEventListener()`:

```js-nolint
addEventListener("cookiechange", (event) => { })
```

Alternatively, assign to the [event handler property](/en-US/docs/Web/API/Document_Object_Model/Events#using_onevent_properties) of the interface:

```js-nolint
oncookiechange = (event) => { }
```

## Event type

An `ExtendableCookieChangeEvent`. Inherits from `ExtendableEvent`.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ServiceWorkerGlobalScope.cookiechange_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/cookiechange_event#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ServiceWorkerGlobalScope.cookiechange_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/cookiechange_event#browser_compatibility>_
