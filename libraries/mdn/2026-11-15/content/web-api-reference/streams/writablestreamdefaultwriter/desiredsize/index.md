---
title: "WritableStreamDefaultWriter: desiredSize property"
short-title: desiredSize
slug: Web/API/WritableStreamDefaultWriter/desiredSize
page-type: web-api-instance-property
browser-compat: api.WritableStreamDefaultWriter.desiredSize
---

> **Note:** This feature is available in Web Workers.

The **`desiredSize`** read-only property of the
`WritableStreamDefaultWriter` interface returns the desired size required
to fill the stream's internal queue.

## Value

A number, or `null`.

The number can be negative if the queue is over-full. When a custom queuing strategy is used, its chunk sizes can cause the number to have a fractional component. The value is `null` if the stream is erroring or errored, and `0` if it is closed.

### Exceptions

- `TypeError`
  - : The writer's lock is released.

## Examples

```js
const writableStream = new WritableStream(
  {
    write(chunk) {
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

// …

// return stream's desired size
const size = writer.desiredSize;
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.WritableStreamDefaultWriter.desiredSize`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/WritableStreamDefaultWriter/desiredSize#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.WritableStreamDefaultWriter.desiredSize`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/WritableStreamDefaultWriter/desiredSize#browser_compatibility>_
