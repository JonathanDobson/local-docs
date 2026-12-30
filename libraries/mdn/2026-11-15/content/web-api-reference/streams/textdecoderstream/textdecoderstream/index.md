---
title: "TextDecoderStream: TextDecoderStream() constructor"
short-title: TextDecoderStream()
slug: Web/API/TextDecoderStream/TextDecoderStream
page-type: web-api-constructor
browser-compat: api.TextDecoderStream.TextDecoderStream
---

> **Note:** This feature is available in Web Workers.

The **`TextDecoderStream()`** constructor creates a new `TextDecoderStream` object which is used to convert a stream of text in a binary encoding into strings.

## Syntax

```js-nolint
new TextDecoderStream(label)
new TextDecoderStream(label, options)
```

### Parameters

- `label`
  - : A string defaulting to `utf-8`.
    This may be [any valid label](/en-US/docs/Web/API/Encoding_API/Encodings).
- `options` _(optional)_
  - : An object with the following properties:
    - `fatal` _(optional)_
      - : A boolean value indicating if the `TextDecoder.decode()` method must throw a `TypeError` when decoding invalid data.
        It defaults to `false`, which means that the decoder will substitute malformed data with a replacement character.

    - `ignoreBOM` _(optional)_
      - : A boolean value indicating whether the [byte order mark](https://www.w3.org/International/questions/qa-byte-order-mark) will be included in the output or skipped over.
        It defaults to `false`, which means that the byte order mark will be skipped over when decoding and will not be included in the decoded text.

### Exceptions

- `RangeError`
  - : Thrown if the value of `label` is unknown, or is one of the values leading to a `'replacement'` decoding algorithm (`"iso-2022-cn"` or `"iso-2022-cn-ext"`).

## Examples

The following example demonstrates how to decode binary data retrieved from a `fetch()` call.
The data will be interpreted as UTF-8, as no `label` has been passed.

```js
const response = await fetch("https://example.com");
const stream = response.body.pipeThrough(new TextDecoderStream());
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.TextDecoderStream.TextDecoderStream`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/TextDecoderStream/TextDecoderStream#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.TextDecoderStream.TextDecoderStream`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/TextDecoderStream/TextDecoderStream#browser_compatibility>_
