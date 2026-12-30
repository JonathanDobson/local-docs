---
title: "TextEncoderStream: TextEncoderStream() constructor"
short-title: TextEncoderStream()
slug: Web/API/TextEncoderStream/TextEncoderStream
page-type: web-api-constructor
browser-compat: api.TextEncoderStream.TextEncoderStream
---

> **Note:** This feature is available in Web Workers.

The **`TextEncoderStream()`** constructor creates a new `TextEncoderStream` object which is used to convert a stream of strings into bytes using UTF-8 encoding.

## Syntax

```js-nolint
new TextEncoderStream()
```

### Parameters

None.

## Examples

In this example a `TextEncoderStream` is created and used to upload a stream of text.

```js
const body = textStream.pipeThrough(new TextEncoderStream());
fetch("/dest", {
  method: "POST",
  body,
  headers: { "Content-Type": "text/plain; charset=UTF-8" },
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.TextEncoderStream.TextEncoderStream`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/TextEncoderStream/TextEncoderStream#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.TextEncoderStream.TextEncoderStream`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/TextEncoderStream/TextEncoderStream#browser_compatibility>_
