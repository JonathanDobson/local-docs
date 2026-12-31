---
title: "TextEncoderStream: writable property"
short-title: writable
slug: Web/API/TextEncoderStream/writable
page-type: web-api-instance-property
browser-compat: api.TextEncoderStream.writable
---

> **Note:** This feature is available in Web Workers.

The **`writable`** read-only property of the `TextEncoderStream` interface returns a `WritableStream` that accepts strings to be encoded into binary data.

## Value

A `WritableStream`.

## Examples

This example creates a `TextEncoderStream` that encodes strings as UTF-8. It writes some strings to the `writable` stream, then reads the encoded binary data from the `readable` stream.

```js
const stream = new TextEncoderStream();

// Write data to be encoded
const data = "你好世界";
const writer = stream.writable.getWriter();
writer.write(data);
writer.close();

// Read compressed data
const reader = stream.readable.getReader();
let done = false;
let output = [];
while (!done) {
  const result = await reader.read();
  if (result.value) {
    output.push(...result.value);
  }
  done = result.done;
}
console.log(new Uint8Array(output).toBase64()); // 5L2g5aW95LiW55WM
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.TextEncoderStream.writable`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/TextEncoderStream/writable#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.TextEncoderStream.writable`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/TextEncoderStream/writable#browser_compatibility>_

## See also

- `TransformStream.writable`
