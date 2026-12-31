---
title: "ReadableStreamDefaultController: error() method"
short-title: error()
slug: Web/API/ReadableStreamDefaultController/error
page-type: web-api-instance-method
browser-compat: api.ReadableStreamDefaultController.error
---

> **Note:** This feature is available in Web Workers.

The **`error()`** method of the
`ReadableStreamDefaultController` interface causes any future interactions
with the associated stream to error.

> [!NOTE]
> The `error()` method can be called
> more than once, and can be called when the stream is not readable.

## Syntax

```js-nolint
error(e)
```

### Parameters

- `e`
  - : The error you want future interactions to fail with.

### Return value

None (`undefined`).

### Exceptions

- `TypeError`
  - : Thrown if the source object is not a `ReadableStreamDefaultController`.

## Examples

The [A readable stream with an underlying push source and backpressure support](https://streams.spec.whatwg.org/#example-rs-push-backpressure) example in the spec
provides a good example of using
`ReadableStreamDefaultController.desiredSize` to manually detect when the
stream is full and apply backpressure, and also of using `error()` to
manually trigger a stream error if another part of the system it relies on fails.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ReadableStreamDefaultController.error`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamDefaultController/error#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ReadableStreamDefaultController.error`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamDefaultController/error#browser_compatibility>_

## See also

- [Using readable streams](/en-US/docs/Web/API/Streams_API/Using_readable_streams)
- `ReadableStreamDefaultController`
