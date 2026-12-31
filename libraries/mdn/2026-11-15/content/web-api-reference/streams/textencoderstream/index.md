---
title: TextEncoderStream
slug: Web/API/TextEncoderStream
page-type: web-api-interface
browser-compat: api.TextEncoderStream
---

> **Note:** This feature is available in Web Workers.

The **`TextEncoderStream`** interface of the Encoding API converts a stream of strings into bytes in the UTF-8 encoding. It is the streaming equivalent of `TextEncoder`.
It implements the same shape as a `TransformStream`, allowing it to be used in `ReadableStream.pipeThrough()` and similar methods.

## Constructor

- `TextEncoderStream()`
  - : Creates a new `TextEncoderStream` object.

## Instance properties

- `TextEncoderStream.encoding` _(read-only)_
  - : Always returns `"utf-8"`.
- `TextEncoderStream.readable` _(read-only)_
  - : Returns the `ReadableStream` instance controlled by this object.
- `TextEncoderStream.writable` _(read-only)_
  - : Returns the `WritableStream` instance controlled by this object.

## Examples

[Examples of streaming structured data and HTML](https://streams.spec.whatwg.org/demos/)

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.TextEncoderStream`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/TextEncoderStream#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.TextEncoderStream`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/TextEncoderStream#browser_compatibility>_

## See also

- `TextDecoderStream`
- `TextEncoder`
- `TransformStream`
- [Streams API Concepts](/en-US/docs/Web/API/Streams_API/Concepts)
- [Experimenting with the Streams API](https://deanhume.com/experimenting-with-the-streams-api/)
- [Streaming requests with the fetch API](https://developer.chrome.com/docs/capabilities/web-apis/fetch-streaming-requests), developer.chrome.com (2020)
