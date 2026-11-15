---
title: "ServiceWorkerGlobalScope: push event"
short-title: push
slug: Web/API/ServiceWorkerGlobalScope/push_event
page-type: web-api-event
browser-compat: api.ServiceWorkerGlobalScope.push_event
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is only available in Service Workers.

The **`push`** event is sent to a service worker's global scope (represented by the `ServiceWorkerGlobalScope` interface) when the service worker has received a push message.

This event is not cancelable and does not bubble.

## Syntax

Use the event name in `addEventListener()`:

```js-nolint
addEventListener("push", (event) => { })
```

Alternatively, assign to the [event handler property](/en-US/docs/Web/API/Document_Object_Model/Events#using_onevent_properties) of the interface:

```js-nolint
onpush = (event) => { }
```

## Event type

A `PushEvent`. Inherits from `Event`.

## Example

This example sets up a handler for `push` events that takes JSON data, parses it, and dispatches the message for handling based on information contained within the message.

```js
self.addEventListener("push", (event) => {
  let message = event.data.json();

  switch (message.type) {
    case "init":
      doInit();
      break;
    case "shutdown":
      doShutdown();
      break;
  }
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ServiceWorkerGlobalScope.push_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/push_event#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ServiceWorkerGlobalScope.push_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/push_event#browser_compatibility>_

## See also

- [Using the Push API](/en-US/docs/Web/API/Push_API)
- `pushsubscriptionchange` event
