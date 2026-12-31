---
title: "TransformStream: writable property"
short-title: writable
slug: Web/API/TransformStream/writable
page-type: web-api-instance-property
browser-compat: api.TransformStream.writable
---

> **Note:** This feature is available in Web Workers.

The **`writable`** read-only property of the `TransformStream` interface returns the `WritableStream` instance controlled by this `TransformStream`. This stream accepts input data that will be transformed and emitted to the `readable` stream.

## Value

A `WritableStream`.

## Examples

This example creates a `TransformStream` that converts all input text to uppercase letters. It writes some text to the `writable` stream, then reads the transformed text from the `readable` stream.

```js
const stream = new TransformStream({
  transform(chunk, controller) {
    controller.enqueue(chunk.toUpperCase());
  },
});

// Write data to be transformed
const writer = stream.writable.getWriter();
writer.write("hello ");
writer.write("world");
writer.close();

// Read transformed data
const reader = stream.readable.getReader();
let done = false;
let output = "";
while (!done) {
  const result = await reader.read();
  if (result.value) {
    output += result.value;
  }
  done = result.done;
}
console.log(output); // HELLO WORLD
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.TransformStream.writable`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/TransformStream/writable#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.TransformStream.writable`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/TransformStream/writable#browser_compatibility>_
