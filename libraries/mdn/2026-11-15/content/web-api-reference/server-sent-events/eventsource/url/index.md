---
title: "EventSource: url property"
short-title: url
slug: Web/API/EventSource/url
page-type: web-api-instance-property
browser-compat: api.EventSource.url
---

> **Note:** This feature is available in Web Workers.

The **`url`** read-only property of the
`EventSource` interface returns a string representing the
URL of the source.

## Value

A string representing the URL of the source.

## Examples

```js
const evtSource = new EventSource("sse.php");
console.log(evtSource.url);
```

> [!NOTE]
> You can find a full example on GitHub — see [Simple SSE demo using PHP](https://github.com/mdn/dom-examples/tree/main/server-sent-events).

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.EventSource.url`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/EventSource/url#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.EventSource.url`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/EventSource/url#browser_compatibility>_

## See also

- `EventSource`
