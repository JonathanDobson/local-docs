---
title: "TransformStreamDefaultController: enqueue() method"
short-title: enqueue()
slug: Web/API/TransformStreamDefaultController/enqueue
page-type: web-api-instance-method
browser-compat: api.TransformStreamDefaultController.enqueue
---

> **Note:** This feature is available in Web Workers.

The **`enqueue()`** method of the `TransformStreamDefaultController` interface enqueues the given chunk in the readable side of the stream.

For more information on readable streams and chunks see [Using Readable Streams](/en-US/docs/Web/API/Streams_API/Using_readable_streams).

## Syntax

```js-nolint
enqueue(chunk)
```

### Parameters

- `chunk`
  - : The chunk being queued. A chunk is a single piece of data. It can be any type of data, and a stream can contain chunks of different types.

### Return value

None (`undefined`).

### Exceptions

- `TypeError`
  - : The stream is not readable.
    This might occur if the stream is errored via `controller.error()`, or when it is closed without its controller's `controller.close()` method ever being called.

## Examples

In this example an encoded chunk is passed to the queue using the `enqueue()` method.

```js
const textEncoderStream = new TransformStream({
  transform(chunk, controller) {
    controller.enqueue(new TextEncoder().encode(chunk));
  },
  flush(controller) {
    controller.terminate();
  },
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.TransformStreamDefaultController.enqueue`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/TransformStreamDefaultController/enqueue#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.TransformStreamDefaultController.enqueue`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/TransformStreamDefaultController/enqueue#browser_compatibility>_
