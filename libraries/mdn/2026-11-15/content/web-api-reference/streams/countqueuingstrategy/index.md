---
title: CountQueuingStrategy
slug: Web/API/CountQueuingStrategy
page-type: web-api-interface
browser-compat: api.CountQueuingStrategy
---

> **Note:** This feature is available in Web Workers.

The **`CountQueuingStrategy`** interface of the [Streams API](/en-US/docs/Web/API/Streams_API) provides a built-in chunk counting queuing strategy that can be used when constructing streams.

## Constructor

- `CountQueuingStrategy()`
  - : Creates a new `CountQueuingStrategy` object instance.

## Instance properties

- `CountQueuingStrategy.highWaterMark` _(read-only)_
  - : The total number of chunks that can be contained in the internal queue before [backpressure](/en-US/docs/Web/API/Streams_API/Concepts#backpressure) is applied.

## Instance methods

- `CountQueuingStrategy.size()`
  - : Always returns `1`.

## Examples

```js
const queueingStrategy = new CountQueuingStrategy({ highWaterMark: 1 });

const writableStream = new WritableStream(
  {
    // Implement the sink
    write(chunk) {
      // …
    },
    close() {
      // …
    },
    abort(err) {
      console.log("Sink error:", err);
    },
  },
  queueingStrategy,
);

const size = queueingStrategy.size();
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.CountQueuingStrategy`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/CountQueuingStrategy#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.CountQueuingStrategy`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/CountQueuingStrategy#browser_compatibility>_

## See also

- Streams API
- `CountQueuingStrategy()` constructor
- [Internal queues and queuing strategies](/en-US/docs/Web/API/Streams_API/Concepts#internal_queues_and_queuing_strategies)
