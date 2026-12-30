---
title: "TextDecoderStream: readable property"
short-title: readable
slug: Web/API/TextDecoderStream/readable
page-type: web-api-instance-property
browser-compat: api.TextDecoderStream.readable
---

> **Note:** This feature is available in Web Workers.

The **`readable`** read-only property of the `TextDecoderStream` interface returns a `ReadableStream` that emits decoded strings.

## Value

A `ReadableStream`.

## Examples

This example creates a `TextDecoderStream` that decodes UTF-8 encoded binary data. It writes some encoded binary data to the `writable` stream, then reads the decoded text from the `readable` stream.

```js
const stream = new TextDecoderStream();

// Write data to be decoded
const data = Uint8Array.fromBase64("5L2g5aW95LiW55WM");
const writer = stream.writable.getWriter();
writer.write(data);
writer.close();

// Read decoded data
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
console.log(output); // 你好世界
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.TextDecoderStream.readable`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/TextDecoderStream/readable#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.TextDecoderStream.readable`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/TextDecoderStream/readable#browser_compatibility>_

## See also

- `TransformStream.readable`
