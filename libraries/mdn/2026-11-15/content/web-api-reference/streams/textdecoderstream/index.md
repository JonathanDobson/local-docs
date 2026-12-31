---
title: TextDecoderStream
slug: Web/API/TextDecoderStream
page-type: web-api-interface
browser-compat: api.TextDecoderStream
---

> **Note:** This feature is available in Web Workers.

The **`TextDecoderStream`** interface of the Encoding API converts a stream of text in a binary encoding, such as UTF-8 etc., to a stream of strings.
It is the streaming equivalent of `TextDecoder`.
It implements the same shape as a `TransformStream`, allowing it to be used in `ReadableStream.pipeThrough()` and similar methods.

## Constructor

- `TextDecoderStream()`
  - : Creates a new `TextDecoderStream` object.

## Instance properties

- `TextDecoderStream.encoding` _(read-only)_
  - : An encoding.
- `TextDecoderStream.fatal` _(read-only)_
  - : A `Boolean` indicating if the error mode is fatal.
- `TextDecoderStream.ignoreBOM` _(read-only)_
  - : A `Boolean` indicating whether the byte order mark is ignored.
- `TextDecoderStream.readable` _(read-only)_
  - : Returns the `ReadableStream` instance controlled by this object.
- `TextDecoderStream.writable` _(read-only)_
  - : Returns the `WritableStream` instance controlled by this object.

## Examples

[Examples of streaming structured data and HTML](https://streams.spec.whatwg.org/demos/)

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.TextDecoderStream`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/TextDecoderStream#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.TextDecoderStream`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/TextDecoderStream#browser_compatibility>_

## See also

- `TextEncoderStream`
- `TextDecoder`
- `TransformStream`
- [Streams API Concepts](/en-US/docs/Web/API/Streams_API/Concepts)
- [Experimenting with the Streams API](https://deanhume.com/experimenting-with-the-streams-api/)
- [Streaming requests with the fetch API](https://developer.chrome.com/docs/capabilities/web-apis/fetch-streaming-requests), developer.chrome.com (2020)
