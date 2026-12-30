---
title: "ReadableStreamBYOBReader: closed property"
short-title: closed
slug: Web/API/ReadableStreamBYOBReader/closed
page-type: web-api-instance-property
browser-compat: api.ReadableStreamBYOBReader.closed
---

> **Note:** This feature is available in Web Workers.

The **`closed`** read-only property of the `ReadableStreamBYOBReader` interface returns a `Promise` that fulfills when the stream closes, or rejects if the stream throws an error or the reader's lock is released.

This property enables you to write code that responds to an end to the streaming process.

## Value

A `Promise`.

## Examples

The code below shows the pattern for handling the closed/error state of a BYOBReader.

```js
const reader = stream.getReader({ mode: "byob" });
reader.closed
  .then(() => {
    // Resolved - code to handle stream closing
  })
  .catch(() => {
    // Rejected - code to handle error
  });
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ReadableStreamBYOBReader.closed`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBReader/closed#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ReadableStreamBYOBReader.closed`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBReader/closed#browser_compatibility>_

## See also

- `ReadableStreamBYOBReader()` constructor
- [Using readable byte stream](/en-US/docs/Web/API/Streams_API/Using_readable_byte_streams)
