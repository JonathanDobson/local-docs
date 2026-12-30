---
title: "ReadableByteStreamController: byobRequest property"
short-title: byobRequest
slug: Web/API/ReadableByteStreamController/byobRequest
page-type: web-api-instance-property
browser-compat: api.ReadableByteStreamController.byobRequest
---

> **Note:** This feature is available in Web Workers.

The **`byobRequest`** read-only property of the `ReadableByteStreamController` interface returns the current BYOB request, or `null` if there are no pending requests.

An underlying byte source should check this property, and use it to write data to the stream if it exists (rather than using `ReadableByteStreamController.enqueue()`).
This will result in an efficient zero-byte transfer of the data to the consumer.

## Value

A `ReadableStreamBYOBRequest` object instance, or `null`.

## Examples

The example in [Using readable byte streams > Creating a readable socket push byte stream](/en-US/docs/Web/API/Streams_API/Using_readable_byte_streams#creating_a_readable_socket_push_byte_stream) shows how you use a `byobRequest` to transfer data (if it exists), or otherwise copy the data to the stream's internal queues using `ReadableByteStreamController.enqueue()`.

The relevant code is reproduced below.
If the `byobRequest` exists, data is read into `controller.byobRequest.view`, and then `ReadableStreamBYOBRequest.respond()` is called to signal the amount of data that is ready to transfer.

```js
if (controller.byobRequest) {
  const v = controller.byobRequest.view;
  bytesRead = socket.readInto(v.buffer, v.byteOffset, v.byteLength);
  if (bytesRead === 0) {
    controller.close();
  }
  controller.byobRequest.respond(bytesRead);
} else {
  // Write to data using enqueue().
}
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ReadableByteStreamController.byobRequest`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ReadableByteStreamController/byobRequest#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ReadableByteStreamController.byobRequest`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ReadableByteStreamController/byobRequest#browser_compatibility>_

## See also

- [Using readable byte streams](/en-US/docs/Web/API/Streams_API/Using_readable_byte_streams)
- `ReadableByteStreamController`
