---
title: "ReadableStreamBYOBReader: ReadableStreamBYOBReader() constructor"
short-title: ReadableStreamBYOBReader()
slug: Web/API/ReadableStreamBYOBReader/ReadableStreamBYOBReader
page-type: web-api-constructor
browser-compat: api.ReadableStreamBYOBReader.ReadableStreamBYOBReader
---

> **Note:** This feature is available in Web Workers.

The **`ReadableStreamBYOBReader()`** constructor creates and returns a `ReadableStreamBYOBReader` object instance.

> [!NOTE]
> You generally wouldn't use this constructor manually;
> instead, you'd use the `ReadableStream.getReader()` method with the argument `"byob"`.

## Syntax

```js-nolint
new ReadableStreamBYOBReader(stream)
```

### Parameters

- `stream`
  - : The `ReadableStream` to be read.

### Return value

An instance of the `ReadableStreamBYOBReader` object.

### Exceptions

- `TypeError`
  - : Thrown if the supplied `stream` parameter is not a `ReadableStream`, or it is already locked for reading by another reader, or its stream controller is not a `ReadableByteStreamController`.

## Examples

The constructor is rarely called directly.
Instead call `ReadableStream.getReader()` as shown:

```js
const reader = stream.getReader({ mode: "byob" });
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ReadableStreamBYOBReader.ReadableStreamBYOBReader`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBReader/ReadableStreamBYOBReader#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ReadableStreamBYOBReader.ReadableStreamBYOBReader`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBReader/ReadableStreamBYOBReader#browser_compatibility>_

## See also

- `ReadableStreamBYOBReader`
- [Using readable byte stream](/en-US/docs/Web/API/Streams_API/Using_readable_byte_streams)
