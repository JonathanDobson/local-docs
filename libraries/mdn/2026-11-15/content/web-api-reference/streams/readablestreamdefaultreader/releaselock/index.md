---
title: "ReadableStreamDefaultReader: releaseLock() method"
short-title: releaseLock()
slug: Web/API/ReadableStreamDefaultReader/releaseLock
page-type: web-api-instance-method
browser-compat: api.ReadableStreamDefaultReader.releaseLock
---

> **Note:** This feature is available in Web Workers.

The **`releaseLock()`** method of the `ReadableStreamDefaultReader` interface releases the reader's lock on the stream.

If the associated stream is errored when the lock is released, the reader will appear errored in that same way subsequently; otherwise, the reader will appear closed.

If the reader's lock is released while it still has pending read requests then the promises returned by the reader's `ReadableStreamDefaultReader.read()` method are immediately rejected with a `TypeError`.
Unread chunks remain in the stream's internal queue and can be read later by acquiring a new reader.

## Syntax

```js-nolint
releaseLock()
```

### Parameters

None.

### Return value

None (`undefined`).

### Exceptions

- `TypeError`
  - : Thrown if the source object is not a `ReadableStreamDefaultReader`.

## Examples

```js
function fetchStream() {
  const reader = stream.getReader();

  // …

  reader.releaseLock();

  // …
}
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ReadableStreamDefaultReader.releaseLock`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamDefaultReader/releaseLock#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ReadableStreamDefaultReader.releaseLock`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamDefaultReader/releaseLock#browser_compatibility>_

## See also

- `ReadableStreamDefaultReader()` constructor
- [Using readable streams](/en-US/docs/Web/API/Streams_API/Using_readable_streams)
