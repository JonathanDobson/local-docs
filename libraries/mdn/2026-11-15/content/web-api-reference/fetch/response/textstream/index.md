---
title: "Response: textStream() method"
short-title: textStream()
slug: Web/API/Response/textStream
page-type: web-api-instance-method
status:
  - experimental
browser-compat: api.Response.textStream
---

> **Note:** This feature is available in Web Workers.

> **Experimental:** this is an experimental technology. Check browser compatibility before using it in production.

The **`textStream()`** method of the `Response` interface returns a `ReadableStream` that can be used to read the contents of the response body in chunks of UTF-8.

This provides an easier mechanism for streaming the response body than piping the `Response.body` byte stream through a `TextDecoderStream`.

> [!NOTE]
> If invoked on a `Response` with a null body, for example a `204` response, `textStream()` will return a valid empty stream.

## Syntax

```js-nolint
textStream()
```

### Parameters

None.

### Return value

A `ReadableStream`.

### Exceptions

- `TypeError`
  - : Thrown if the response body is [disturbed or locked](/en-US/docs/Web/API/Fetch_API/Using_Fetch#locked_and_disturbed_streams).

## Examples

### Reading response body content as a text stream

This example shows how to read a response body as a text stream.

We `fetch()` a URL to get a `Response`, obtain a `ReadableStream` of its body using `textStream()`, then read the text via a reader created using `ReadableStream.getReader()`.

```js
const pElem = document.querySelector("p");

async function streamResponseText(url) {
  const response = await fetch(url);
  const textStream = response.textStream();
  // instead of
  // const textStream = response.body.pipeThrough(new TextDecoderStream());

  const reader = textStream.getReader();

  while (true) {
    const { value, done } = await reader.read();
    if (done) break;
    pElem.textContent += value;
  }
}

streamResponseText("https://www.example.com");
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Response.textStream`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Response/textStream#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Response.textStream`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Response/textStream#browser_compatibility>_

## See also

- `ReadableStream`
- `ReadableStream.getReader()`
- `Request.body`
- `Request.textStream()`
