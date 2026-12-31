---
title: "ByteLengthQueuingStrategy: ByteLengthQueuingStrategy() constructor"
short-title: ByteLengthQueuingStrategy()
slug: Web/API/ByteLengthQueuingStrategy/ByteLengthQueuingStrategy
page-type: web-api-constructor
browser-compat: api.ByteLengthQueuingStrategy.ByteLengthQueuingStrategy
---

> **Note:** This feature is available in Web Workers.

The **`ByteLengthQueuingStrategy()`**
constructor creates and returns a `ByteLengthQueuingStrategy` object
instance.

## Syntax

```js-nolint
new ByteLengthQueuingStrategy(options)
```

### Parameters

- `options`
  - : An object with the following property:
    - `highWaterMark`
      - : The total number of bytes that can be contained in the internal queue before backpressure is applied.

        Unlike [`CountQueuingStrategy()`](/en-US/docs/Web/API/CountQueuingStrategy/CountQueuingStrategy) where `highWaterMark` specifies a simple count of the number of chunks, with `ByteLengthQueuingStrategy()`, `highWaterMark` specifies a number of _bytes_ — specifically, given a stream of chunks, how many bytes worth of those chunks (rather than a count of how many of those chunks) can be contained in the internal queue before backpressure is applied.

### Return value

An instance of the `ByteLengthQueuingStrategy` object.

### Exceptions

None.

## Examples

```js
const queuingStrategy = new ByteLengthQueuingStrategy({
  highWaterMark: 1 * 1024,
});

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
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ByteLengthQueuingStrategy.ByteLengthQueuingStrategy`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ByteLengthQueuingStrategy/ByteLengthQueuingStrategy#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ByteLengthQueuingStrategy.ByteLengthQueuingStrategy`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ByteLengthQueuingStrategy/ByteLengthQueuingStrategy#browser_compatibility>_

## See also

- `ByteLengthQueuingStrategy` interface
