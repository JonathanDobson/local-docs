---
title: "MessageEvent: lastEventId property"
short-title: lastEventId
slug: Web/API/MessageEvent/lastEventId
page-type: web-api-instance-property
browser-compat: api.MessageEvent.lastEventId
---

> **Note:** This feature is available in Web Workers.

The **`lastEventId`** read-only property of the
`MessageEvent` interface is a string representing a
unique ID for the event.

## Value

A string representing the ID.

## Examples

```js
myWorker.onmessage = (e) => {
  result.textContent = e.data;
  console.log("Message received from worker");
  console.log(e.lastEventId);
};
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.MessageEvent.lastEventId`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent/lastEventId#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.MessageEvent.lastEventId`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent/lastEventId#browser_compatibility>_

## See also

- `ExtendableMessageEvent` — similar to this interface but used in
  interfaces that needs to give more flexibility to authors.
