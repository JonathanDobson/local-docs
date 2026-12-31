---
title: "WritableStream: abort() method"
short-title: abort()
slug: Web/API/WritableStream/abort
page-type: web-api-instance-method
browser-compat: api.WritableStream.abort
---

> **Note:** This feature is available in Web Workers.

The **`abort()`** method of the `WritableStream` interface aborts the stream, signaling that the producer can no longer successfully write to the stream and it is to be immediately moved to an error state, with any queued writes discarded.

## Syntax

```js-nolint
abort(reason)
```

### Parameters

- `reason`
  - : A string providing a human-readable reason for the abort.

### Return value

A `Promise`, which fulfills with `undefined`.

### Exceptions

- `TypeError`
  - : The stream you are trying to abort is not a `WritableStream`, or it is locked.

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

// abort the stream later on, when required
writableStream.abort();
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.WritableStream.abort`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/WritableStream/abort#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.WritableStream.abort`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/WritableStream/abort#browser_compatibility>_
