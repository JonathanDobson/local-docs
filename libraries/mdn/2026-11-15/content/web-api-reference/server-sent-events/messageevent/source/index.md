---
title: "MessageEvent: source property"
short-title: source
slug: Web/API/MessageEvent/source
page-type: web-api-instance-property
browser-compat: api.MessageEvent.source
---

> **Note:** This feature is available in Web Workers.

The **`source`** read-only property of the
`MessageEvent` interface is a `MessageEventSource` (which can be
a WindowProxy, `MessagePort`, or
`ServiceWorker` object) representing the message emitter.

## Value

a `MessageEventSource` (which can be a WindowProxy,
`MessagePort`, or `ServiceWorker` object) representing the
message emitter.

## Examples

```js
myWorker.onmessage = (e) => {
  result.textContent = e.data;
  console.log("Message received from worker");
  console.log(e.source);
};
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.MessageEvent.source`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent/source#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.MessageEvent.source`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent/source#browser_compatibility>_

## See also

- `ExtendableMessageEvent` — similar to this interface but used in
  interfaces that needs to give more flexibility to authors.
