---
title: "EventSource: withCredentials property"
short-title: withCredentials
slug: Web/API/EventSource/withCredentials
page-type: web-api-instance-property
browser-compat: api.EventSource.withCredentials
---

> **Note:** This feature is available in Web Workers.

The **`withCredentials`** read-only property of the
`EventSource` interface returns a boolean value indicating whether
the `EventSource` object was instantiated with CORS credentials set.

## Value

A boolean value indicating whether the `EventSource` object was
instantiated with CORS credentials set (`true`), or not (`false`,
the default).

## Examples

```js
const evtSource = new EventSource("sse.php");
console.log(evtSource.withCredentials);
```

> [!NOTE]
> You can find a full example on GitHub — see [Simple SSE demo using PHP](https://github.com/mdn/dom-examples/tree/main/server-sent-events).

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.EventSource.withCredentials`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/EventSource/withCredentials#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.EventSource.withCredentials`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/EventSource/withCredentials#browser_compatibility>_

## See also

- `EventSource`
