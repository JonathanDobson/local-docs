---
title: "CountQueuingStrategy: CountQueuingStrategy() constructor"
short-title: CountQueuingStrategy()
slug: Web/API/CountQueuingStrategy/CountQueuingStrategy
page-type: web-api-constructor
browser-compat: api.CountQueuingStrategy.CountQueuingStrategy
---

> **Note:** This feature is available in Web Workers.

The **`CountQueuingStrategy()`** constructor
creates and returns a `CountQueuingStrategy` object instance.

## Syntax

```js-nolint
new CountQueuingStrategy(options)
```

### Parameters

- `options`
  - : An object with the following property:
    - `highWaterMark`
      - : The total number of chunks that can be contained in the internal
        queue before backpressure is applied.

### Return value

An instance of the `CountQueuingStrategy` object.

### Exceptions

None.

## Examples

```js
const queuingStrategy = new CountQueuingStrategy({ highWaterMark: 1 });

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
  queuingStrategy,
);

const size = queuingStrategy.size();
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.CountQueuingStrategy.CountQueuingStrategy`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/CountQueuingStrategy/CountQueuingStrategy#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.CountQueuingStrategy.CountQueuingStrategy`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/CountQueuingStrategy/CountQueuingStrategy#browser_compatibility>_

## See also

- `CountQueuingStrategy`
