---
title: "EventSource: close() method"
short-title: close()
slug: Web/API/EventSource/close
page-type: web-api-instance-method
browser-compat: api.EventSource.close
---

> **Note:** This feature is available in Web Workers.

The **`close()`** method of the `EventSource`
interface closes the connection, if one is made, and sets the
`EventSource.readyState` attribute to `2` (closed).

> [!NOTE]
> If the connection is already closed, the method does nothing.

## Syntax

```js-nolint
close()
```

### Parameters

None.

### Return value

None (`undefined`).

## Examples

```js
const button = document.querySelector("button");
const evtSource = new EventSource("sse.php");

button.onclick = () => {
  console.log("Connection closed");
  evtSource.close();
};
```

> [!NOTE]
> You can find a full example on GitHub — see [Simple SSE demo using PHP](https://github.com/mdn/dom-examples/tree/main/server-sent-events).

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.EventSource.close`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/EventSource/close#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.EventSource.close`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/EventSource/close#browser_compatibility>_

## See also

- `EventSource`
