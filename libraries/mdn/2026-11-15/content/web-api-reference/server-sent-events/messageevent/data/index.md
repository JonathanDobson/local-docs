---
title: "MessageEvent: data property"
short-title: data
slug: Web/API/MessageEvent/data
page-type: web-api-instance-property
browser-compat: api.MessageEvent.data
---

> **Note:** This feature is available in Web Workers.

The **`data`** read-only property of the
`MessageEvent` interface represents the data sent by the message emitter.

## Value

The data sent by the message emitter; this can be any data type, depending on what originated this event.

## Examples

```js
myWorker.onmessage = (e) => {
  result.textContent = e.data;
  console.log("Message received from worker");
};
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.MessageEvent.data`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent/data#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.MessageEvent.data`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent/data#browser_compatibility>_

## See also

- `ExtendableMessageEvent` — similar to this interface but used in
  interfaces that needs to give more flexibility to authors.
