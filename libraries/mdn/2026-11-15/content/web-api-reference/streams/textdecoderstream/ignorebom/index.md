---
title: "TextDecoderStream: ignoreBOM property"
short-title: ignoreBOM
slug: Web/API/TextDecoderStream/ignoreBOM
page-type: web-api-instance-property
browser-compat: api.TextDecoderStream.ignoreBOM
---

> **Note:** This feature is available in Web Workers.

The **`ignoreBOM`** read-only property of the `TextDecoderStream` interface is a `Boolean` indicating whether the [byte order mark](https://www.w3.org/International/questions/qa-byte-order-mark) will be included in the output or skipped over.

## Value

`true` if the [byte order mark](https://www.w3.org/International/questions/qa-byte-order-mark) will be included in the decoded text; `false` if it will be skipped over when decoding and omitted.

## Examples

```js
stream = new TextDecoderStream();
console.log(stream.ignoreBOM); // returns false
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.TextDecoderStream.ignoreBOM`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/TextDecoderStream/ignoreBOM#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.TextDecoderStream.ignoreBOM`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/TextDecoderStream/ignoreBOM#browser_compatibility>_
