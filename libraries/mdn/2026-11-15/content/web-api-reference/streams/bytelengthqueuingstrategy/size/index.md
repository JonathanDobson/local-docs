---
title: "ByteLengthQueuingStrategy: size() method"
short-title: size()
slug: Web/API/ByteLengthQueuingStrategy/size
page-type: web-api-instance-method
browser-compat: api.ByteLengthQueuingStrategy.size
---

> **Note:** This feature is available in Web Workers.

The **`size()`** method of the
`ByteLengthQueuingStrategy` interface returns the given chunk's
`byteLength` property.

## Syntax

```js-nolint
size(chunk)
```

### Parameters

- `chunk`
  - : A chunk of data being passed through the stream.

### Return value

An integer representing the byte length of the given chunk.

## Examples

```js
const queuingStrategy = new ByteLengthQueuingStrategy({ highWaterMark: 1 });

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

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ByteLengthQueuingStrategy.size`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ByteLengthQueuingStrategy/size#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ByteLengthQueuingStrategy.size`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ByteLengthQueuingStrategy/size#browser_compatibility>_

## See also

- `ByteLengthQueuingStrategy()` constructor
