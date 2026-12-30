---
title: "WritableStreamDefaultWriter: closed property"
short-title: closed
slug: Web/API/WritableStreamDefaultWriter/closed
page-type: web-api-instance-property
browser-compat: api.WritableStreamDefaultWriter.closed
---

> **Note:** This feature is available in Web Workers.

The **`closed`** read-only property of the
`WritableStreamDefaultWriter` interface returns a
`Promise` that fulfills if the stream becomes closed, or rejects if
the stream errors or the writer's lock is released.

## Value

A `Promise`.

## Examples

```js
const writableStream = new WritableStream(
  {
    start(controller) {},
    write(chunk, controller) {
      // …
    },
    close() {
      // …
    },
    abort(err) {
      // …
    },
  },
  queuingStrategy,
);

// …

const writer = writableStream.getWriter();

// ..

// check if the stream is closed
writer.closed.then(() => {
  console.log("writer closed");
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.WritableStreamDefaultWriter.closed`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/WritableStreamDefaultWriter/closed#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.WritableStreamDefaultWriter.closed`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/WritableStreamDefaultWriter/closed#browser_compatibility>_
