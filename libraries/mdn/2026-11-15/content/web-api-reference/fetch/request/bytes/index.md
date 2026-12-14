---
title: "Request: bytes() method"
short-title: bytes()
slug: Web/API/Request/bytes
page-type: web-api-instance-method
browser-compat: api.Request.bytes
---

> **Note:** This feature is available in Web Workers.

The **`bytes()`** method of the `Request` interface reads the request body and returns it as a promise that resolves with a `Uint8Array`.

## Syntax

```js-nolint
bytes()
```

### Parameters

None.

### Return value

A promise that resolves with a `Uint8Array`.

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

request.bytes().then((buffer) => {
  // do something with the buffer sent in the request
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Request.bytes`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Request/bytes#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Request.bytes`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Request/bytes#browser_compatibility>_

## See also

- `Response.arrayBuffer()`
