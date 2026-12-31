---
title: "TextDecoderStream: fatal property"
short-title: fatal
slug: Web/API/TextDecoderStream/fatal
page-type: web-api-instance-property
browser-compat: api.TextDecoderStream.fatal
---

> **Note:** This feature is available in Web Workers.

The **`fatal`** read-only property of the `TextDecoderStream` interface is a `Boolean` indicating if the error mode of the `TextDecoderStream` object is set to `fatal`.

If the property is `true` then a decoder will throw a `TypeError` if it encounters malformed data while decoding.
If `false` the decoder will substitute the invalid data with the replacement character `U+FFFD` (�).
The value of the property is set in the [`TextDecoderStream()` constructor](/en-US/docs/Web/API/TextDecoderStream/TextDecoderStream).

## Value

A `Boolean` which will return `true` if the error mode is set to "fatal".
Otherwise it returns `false`, indicating that the error mode is "replacement".

## Examples

```js
stream = new TextDecoderStream();
console.log(stream.fatal); // returns false
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.TextDecoderStream.fatal`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/TextDecoderStream/fatal#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.TextDecoderStream.fatal`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/TextDecoderStream/fatal#browser_compatibility>_
