---
title: ByteLengthQueuingStrategy
slug: Web/API/ByteLengthQueuingStrategy
page-type: web-api-interface
browser-compat: api.ByteLengthQueuingStrategy
---

> **Note:** This feature is available in Web Workers.

The **`ByteLengthQueuingStrategy`** interface of the [Streams API](/en-US/docs/Web/API/Streams_API) provides a built-in byte length queuing strategy that can be used when constructing streams.

## Constructor

- `ByteLengthQueuingStrategy()`
  - : Creates a new `ByteLengthQueuingStrategy` object instance.

## Instance properties

- `ByteLengthQueuingStrategy.highWaterMark` _(read-only)_
  - : The total number of bytes that can be contained in the internal queue before [backpressure](/en-US/docs/Web/API/Streams_API/Concepts#backpressure) is applied.

## Instance methods

- `ByteLengthQueuingStrategy.size()`
  - : Returns the given chunk's `byteLength` property.

## Examples

```js
const queueingStrategy = new ByteLengthQueuingStrategy({ highWaterMark: 1024 });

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
  queueingStrategy,
);

const size = queueingStrategy.size(chunk);
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ByteLengthQueuingStrategy`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ByteLengthQueuingStrategy#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ByteLengthQueuingStrategy`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ByteLengthQueuingStrategy#browser_compatibility>_

## See also

- Streams API
- [Internal queues and queuing strategies](/en-US/docs/Web/API/Streams_API/Concepts#internal_queues_and_queuing_strategies)
- `ByteLengthQueuingStrategy()` constructor
