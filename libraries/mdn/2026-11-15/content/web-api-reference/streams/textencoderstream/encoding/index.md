---
title: "TextEncoderStream: encoding property"
short-title: encoding
slug: Web/API/TextEncoderStream/encoding
page-type: web-api-instance-property
browser-compat: api.TextEncoderStream.encoding
---

> **Note:** This feature is available in Web Workers.

The **`encoding`** read-only property of the `TextEncoderStream` interface returns a
string containing the name of the encoding algorithm used by the current `TextEncoderStream` object.

## Value

A string containing `utf-8` encoded data.

## Examples

The following example demonstrates how to return `encoding` from a `TextEncoderStream` object.

```js
const stream = new TextEncoderStream();
console.log(stream.encoding);
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.TextEncoderStream.encoding`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/TextEncoderStream/encoding#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.TextEncoderStream.encoding`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/TextEncoderStream/encoding#browser_compatibility>_
