---
title: "ExtendableMessageEvent: source property"
short-title: source
slug: Web/API/ExtendableMessageEvent/source
page-type: web-api-instance-property
browser-compat: api.ExtendableMessageEvent.source
---

> **Note:** This feature is only available in Service Workers.

The **`source`** read-only property of the
`ExtendableMessageEvent` interface returns a reference to the
`Client` object from which the message was sent.

## Value

A `Client`, `ServiceWorker` or `MessagePort`
object.

## Examples

When the following code is used inside a service worker to respond to a push messages
by sending the data received via `PushMessageData` to the main context via
a [channel message](/en-US/docs/Web/API/Channel_Messaging_API), the event
object of `onmessage` will be an `ExtendableMessageEvent`.

```js
let port;

self.addEventListener("push", (e) => {
  const obj = e.data.json();

  if (obj.action === "subscribe" || obj.action === "unsubscribe") {
    port.postMessage(obj);
  } else if (obj.action === "init" || obj.action === "chatMsg") {
    port.postMessage(obj);
  }
});

self.onmessage = (e) => {
  console.log(e.source);
  port = e.ports[0];
};
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ExtendableMessageEvent.source`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ExtendableMessageEvent/source#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ExtendableMessageEvent.source`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ExtendableMessageEvent/source#browser_compatibility>_

## See also

- [Using Service Workers](/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers)
- [Service workers basic code example](https://github.com/mdn/dom-examples/tree/main/service-worker/simple-service-worker)
- [Channel Messaging](/en-US/docs/Web/API/Channel_Messaging_API)
