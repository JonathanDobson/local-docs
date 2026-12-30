---
title: "EventSource: readyState property"
short-title: readyState
slug: Web/API/EventSource/readyState
page-type: web-api-instance-property
browser-compat: api.EventSource.readyState
---

> **Note:** This feature is available in Web Workers.

The **`readyState`** read-only property of the
`EventSource` interface returns a number representing the state of the
connection.

## Value

A number which is one of the three possible state constants defined on the `EventSource` interface:

- `EventSource.CONNECTING` (0)
  - : The connection is not yet open.
- `EventSource.OPEN` (1)
  - : The connection is open and ready to communicate.
- `EventSource.CLOSED` (2)
  - : The connection is closed or couldn't be opened.

## Examples

```js
const evtSource = new EventSource("sse.php");
console.log(evtSource.readyState);
```

> [!NOTE]
> You can find a full example on GitHub — see [Simple SSE demo using PHP](https://github.com/mdn/dom-examples/tree/main/server-sent-events).

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.EventSource.readyState`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/EventSource/readyState#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.EventSource.readyState`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/EventSource/readyState#browser_compatibility>_

## See also

- `EventSource`
