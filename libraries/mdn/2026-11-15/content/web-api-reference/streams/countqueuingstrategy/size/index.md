---
title: "CountQueuingStrategy: size() method"
short-title: size()
slug: Web/API/CountQueuingStrategy/size
page-type: web-api-instance-method
browser-compat: api.CountQueuingStrategy.size
---

> **Note:** This feature is available in Web Workers.

The **`size()`** method of the
`CountQueuingStrategy` interface always returns `1`, so that the
total queue size is a count of the number of chunks in the queue.

## Syntax

```js-nolint
size()
```

### Parameters

None.

### Return value

`1`.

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

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.CountQueuingStrategy.size`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/CountQueuingStrategy/size#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.CountQueuingStrategy.size`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/CountQueuingStrategy/size#browser_compatibility>_

## See also

- `CountQueuingStrategy()` constructor
