---
title: "ReadableStreamBYOBRequest: respond() method"
short-title: respond()
slug: Web/API/ReadableStreamBYOBRequest/respond
page-type: web-api-instance-method
browser-compat: api.ReadableStreamBYOBRequest.respond
---

> **Note:** This feature is available in Web Workers.

The **`respond()`** method of the `ReadableStreamBYOBRequest` interface is used to signal to the associated [readable byte stream](/en-US/docs/Web/API/Streams_API/Using_readable_byte_streams) that the specified number of bytes were written into the `ReadableStreamBYOBRequest.view`.

After this method is called, the `view` will be transferred and no longer modifiable.

## Syntax

```js-nolint
respond(bytesWritten)
```

### Parameters

- `bytesWritten`
  - : The number of bytes written into `ReadableStreamBYOBRequest.view`.

### Return value

None (`undefined`).

### Exceptions

- `TypeError`
  - : The request does not have an associated `ReadableByteStreamController` or the view buffer is not detached/cannot be transferred into.

## Examples

The code below is taken from the live examples in [Using readable byte stream](/en-US/docs/Web/API/Streams_API/Using_readable_byte_streams).

The method is called by an underlying byte source as part of making a zero-copy transfer of data to fulfill a pending read request from a consumer.
The underlying source first writes data into the `ReadableStreamBYOBRequest.view` and then calls this `respond()` method to indicate _how_ much data was copied into the buffer, and cause the data to be transferred to the reader.

The code below shows this case using a hypothetical `readInto()` method to copy data into the view:

```js
const v = controller.byobRequest.view;
bytesRead = socket.readInto(v.buffer, v.byteOffset, v.byteLength);
controller.byobRequest.respond(bytesRead);
```

After the operation the `byobRequest.view` is detached and the request should be discarded.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ReadableStreamBYOBRequest.respond`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBRequest/respond#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ReadableStreamBYOBRequest.respond`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBRequest/respond#browser_compatibility>_

## See also

- [Using readable byte stream](/en-US/docs/Web/API/Streams_API/Using_readable_byte_streams)
