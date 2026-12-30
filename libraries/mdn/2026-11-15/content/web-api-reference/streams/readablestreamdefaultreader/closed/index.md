---
title: "ReadableStreamDefaultReader: closed property"
short-title: closed
slug: Web/API/ReadableStreamDefaultReader/closed
page-type: web-api-instance-property
browser-compat: api.ReadableStreamDefaultReader.closed
---

> **Note:** This feature is available in Web Workers.

The **`closed`** read-only property of the
`ReadableStreamDefaultReader` interface returns a
`Promise` that fulfills when the stream closes, or rejects if the
stream throws an error or the reader's lock is released. This property enables you
to write code that responds to an end to the streaming process.

## Value

A `Promise`.

## Examples

In this snippet, a previously-created reader is queried to see if the stream has been
closed. When it is closed, the promise fulfills and the message is logged to the
console.

```js
reader.closed.then(() => {
  console.log("reader closed");
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ReadableStreamDefaultReader.closed`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamDefaultReader/closed#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ReadableStreamDefaultReader.closed`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamDefaultReader/closed#browser_compatibility>_

## See also

- `ReadableStreamDefaultReader()` constructor
- [Using readable streams](/en-US/docs/Web/API/Streams_API/Using_readable_streams)
