---
title: "Request: arrayBuffer() method"
short-title: arrayBuffer()
slug: Web/API/Request/arrayBuffer
page-type: web-api-instance-method
browser-compat: api.Request.arrayBuffer
---

> **Note:** This feature is available in Web Workers.

The **`arrayBuffer()`** method of the `Request` interface
reads the request body and returns it as a promise that resolves with an `ArrayBuffer`.

## Syntax

```js-nolint
arrayBuffer()
```

### Parameters

None.

### Return value

A promise that resolves with an `ArrayBuffer`.

### Exceptions

- `TypeError`
  - : Thrown for one of the following reasons:
    - The request body is [disturbed or locked](/en-US/docs/Web/API/Fetch_API/Using_Fetch#locked_and_disturbed_streams).
    - There was an error decoding the body content (for example, because the `Content-Encoding` header is incorrect).
- `RangeError`
  - : Thrown if there is a problem creating the associated `ArrayBuffer` (for example, if the data size is too large).

## Examples

```js
const myArray = new Uint8Array(10);

const request = new Request("/myEndpoint", {
  method: "POST",
  body: myArray,
});

request.arrayBuffer().then((buffer) => {
  // do something with the buffer sent in the request
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Request.arrayBuffer`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Request/arrayBuffer#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Request.arrayBuffer`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Request/arrayBuffer#browser_compatibility>_

## See also

- `Response.arrayBuffer()`
