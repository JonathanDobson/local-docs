---
title: ExtendableMessageEvent
slug: Web/API/ExtendableMessageEvent
page-type: web-api-interface
browser-compat: api.ExtendableMessageEvent
---

> **Note:** This feature is only available in Service Workers.

The **`ExtendableMessageEvent`** interface of the [Service Worker API](/en-US/docs/Web/API/Service_Worker_API) represents the event object of a `message` event fired on a service worker (when a message is received on the `ServiceWorkerGlobalScope` from another context) — extends the lifetime of such events.

This interface inherits from the `ExtendableEvent` interface.

## Constructor

- `ExtendableMessageEvent()`
  - : Creates a new `ExtendableMessageEvent` object instance.

## Instance properties

_Inherits properties from its parent, `ExtendableEvent`_.

- `ExtendableMessageEvent.data` _(read-only)_
  - : Returns the event's data. It can be any data type. If dispatched in `messageerror` event, the property will be `null`.
- `ExtendableMessageEvent.origin` _(read-only)_
  - : Returns the origin of the `Client` that sent the message.
- `ExtendableMessageEvent.lastEventId` _(read-only)_
  - : Represents, in [server-sent events](/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events), the last event ID of the event source.
- `ExtendableMessageEvent.source` _(read-only)_
  - : Returns a reference to the `Client` object that sent the message.
- `ExtendableMessageEvent.ports` _(read-only)_
  - : Returns the array containing the `MessagePort` objects representing the ports of the associated message channel.

## Instance methods

_Inherits methods from its parent, `ExtendableEvent`_.

## Examples

In the below example a page gets a handle to the `ServiceWorker` object via `ServiceWorkerRegistration.active`, and then calls its `postMessage()` function.

```js
// in the page being controlled
if (navigator.serviceWorker) {
  navigator.serviceWorker.register("service-worker.js");

  navigator.serviceWorker.addEventListener("message", (event) => {
    // event is a MessageEvent object
    console.log(`The service worker sent me a message: ${event.data}`);
  });

  navigator.serviceWorker.ready.then((registration) => {
    registration.active.postMessage("Hi service worker");
  });
}
```

The service worker can receive the message by listening to the `message` event:

```js
// in the service worker
addEventListener("message", (event) => {
  // event is an ExtendableMessageEvent object
  console.log(`The client sent me a message: ${event.data}`);

  event.source.postMessage("Hi client");
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ExtendableMessageEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ExtendableMessageEvent#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ExtendableMessageEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ExtendableMessageEvent#browser_compatibility>_

## See also

- [Using Service Workers](/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers)
- [Service workers basic code example](https://github.com/mdn/dom-examples/tree/main/service-worker/simple-service-worker)
- [Channel Messaging](/en-US/docs/Web/API/Channel_Messaging_API)
