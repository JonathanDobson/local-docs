---
title: "CountQueuingStrategy: highWaterMark property"
short-title: highWaterMark
slug: Web/API/CountQueuingStrategy/highWaterMark
page-type: web-api-instance-property
browser-compat: api.CountQueuingStrategy.highWaterMark
---

> **Note:** This feature is available in Web Workers.

The read-only **`CountQueuingStrategy.highWaterMark`** property returns the total number of chunks that can be contained in the internal queue before backpressure is applied.

## Values

An integer representing a number of chunks.

## Examples

```js
const queueingStrategy = new CountQueuingStrategy({ highWaterMark: 1 });

const readableStream = new ReadableStream(
  {
    start(controller) {
      // …
    },
    pull(controller) {
      // …
    },
    cancel(err) {
      console.log("stream error:", err);
    },
  },
  queuingStrategy,
);

const size = queuingStrategy.size(chunk);
console.log(`highWaterMark value: ${queuingStrategy.highWaterMark}$`);
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.CountQueuingStrategy.highWaterMark`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/CountQueuingStrategy/highWaterMark#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.CountQueuingStrategy.highWaterMark`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/CountQueuingStrategy/highWaterMark#browser_compatibility>_

## See also

- `CountQueuingStrategy()` constructor
