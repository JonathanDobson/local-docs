---
title: "ReadableStreamBYOBReader: cancel() method"
short-title: cancel()
slug: Web/API/ReadableStreamBYOBReader/cancel
page-type: web-api-instance-method
browser-compat: api.ReadableStreamBYOBReader.cancel
---

> **Note:** This feature is available in Web Workers.

The **`cancel()`** method of the `ReadableStreamBYOBReader` interface returns a `Promise` that resolves when the stream is canceled.
Calling this method signals a loss of interest in the stream by a consumer.

> [!NOTE]
> If the reader is active, the `cancel()` method behaves the same as that for the associated stream (`ReadableStream.cancel()`).

## Syntax

```js-nolint
cancel()
cancel(reason)
```

### Parameters

- `reason` _(optional)_
  - : A human-readable reason for the cancellation. The underlying source may or may not use it.

### Return value

A `Promise`, which fulfills with the value given in the `reason` parameter.

### Exceptions

- `TypeError`
  - : The source object is not a `ReadableStreamBYOBReader`, or the stream has no owner.

## Examples

This example code calls the `cancel()` method when a button is pressed, passing the string "user choice" as a reason.
The promise resolves when cancellation completes.

```js
button.addEventListener("click", () => {
  reader.cancel("user choice").then(() => console.log(`cancel complete`));
});
```

Note that this code can be seen running in the [Using readable byte streams](/en-US/docs/Web/API/Streams_API/Using_readable_byte_streams#result) example code (press the **Cancel stream** button).

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ReadableStreamBYOBReader.cancel`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBReader/cancel#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ReadableStreamBYOBReader.cancel`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBReader/cancel#browser_compatibility>_

## See also

- `ReadableStreamBYOBReader()` constructor
- [Using readable byte stream](/en-US/docs/Web/API/Streams_API/Using_readable_byte_streams)
