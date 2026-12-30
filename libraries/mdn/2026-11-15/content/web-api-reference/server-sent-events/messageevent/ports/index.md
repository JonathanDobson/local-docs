---
title: "MessageEvent: ports property"
short-title: ports
slug: Web/API/MessageEvent/ports
page-type: web-api-instance-property
browser-compat: api.MessageEvent.ports
---

> **Note:** This feature is available in Web Workers.

The **`ports`** read-only property of the
`MessageEvent` interface is an array of `MessagePort` objects
containing all `MessagePort` objects sent with the message, in order.

## Value

An array of `MessagePort` objects.

## Examples

```js
onconnect = (e) => {
  const port = e.ports[0];

  port.addEventListener("message", (e) => {
    const workerResult = `Result: ${e.data[0] * e.data[1]}`;
    port.postMessage(workerResult);
  });

  port.start(); // Required when using addEventListener. Otherwise called implicitly by onmessage setter.
};
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.MessageEvent.ports`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent/ports#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.MessageEvent.ports`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent/ports#browser_compatibility>_

## See also

- `ExtendableMessageEvent` — similar to this interface but used in
  interfaces that needs to give more flexibility to authors.
