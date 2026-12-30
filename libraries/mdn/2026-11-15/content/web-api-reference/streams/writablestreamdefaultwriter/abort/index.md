---
title: "WritableStreamDefaultWriter: abort() method"
short-title: abort()
slug: Web/API/WritableStreamDefaultWriter/abort
page-type: web-api-instance-method
browser-compat: api.WritableStreamDefaultWriter.abort
---

> **Note:** This feature is available in Web Workers.

The **`abort()`** method of the
`WritableStreamDefaultWriter` interface aborts the stream, signaling that
the producer can no longer successfully write to the stream and it is to be immediately
moved to an error state, with any queued writes discarded.

If the writer is active, the `abort()` method behaves the same as that for
the associated stream (`WritableStream.abort()`). If not, it returns a
rejected promise.

## Syntax

```js-nolint
abort()
abort(reason)
```

### Parameters

- `reason` _(optional)_
  - : A string representing a human-readable reason for the abort.

### Return value

A `Promise`, which fulfills to `undefined` when the stream is aborted, or
rejects with an error if the writer was inactive or the receiver stream is invalid.

### Exceptions

- `TypeError`
  - : The stream you are trying to abort is not a `WritableStream`, or it is
    locked.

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

// abort the stream when desired
await writer.abort("WritableStream aborted. Reason: ...");
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.WritableStreamDefaultWriter.abort`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/WritableStreamDefaultWriter/abort#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.WritableStreamDefaultWriter.abort`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/WritableStreamDefaultWriter/abort#browser_compatibility>_
