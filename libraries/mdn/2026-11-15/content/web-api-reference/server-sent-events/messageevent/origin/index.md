---
title: "MessageEvent: origin property"
short-title: origin
slug: Web/API/MessageEvent/origin
page-type: web-api-instance-property
browser-compat: api.MessageEvent.origin
---

> **Note:** This feature is available in Web Workers.

The **`origin`** read-only property of the
`MessageEvent` interface is a string representing the
origin of the message emitter.

## Value

A string representing the origin.

## Examples

```js
myWorker.onmessage = (e) => {
  result.textContent = e.data;
  console.log("Message received from worker");
  console.log(e.origin);
};
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.MessageEvent.origin`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent/origin#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.MessageEvent.origin`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent/origin#browser_compatibility>_

## See also

- `ExtendableMessageEvent` — similar to this interface but used in
  interfaces that needs to give more flexibility to authors.
