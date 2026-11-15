---
title: "Request: body property"
short-title: body
slug: Web/API/Request/body
page-type: web-api-instance-property
browser-compat: api.Request.body
---

> **Note:** This feature is available in Web Workers.

The **`body`** read-only property of the `Request`
interface contains a `ReadableStream` with the body contents
that have been added to the request. Note that a request using the
`GET` or `HEAD` method cannot have a body
and `null` is returned in these cases.

## Value

A `ReadableStream` or [`null`](/en-US/docs/Web/JavaScript/Reference/Operators/null).

## Examples

```js
const request = new Request("/myEndpoint", {
  method: "POST",
  body: "Hello world",
});

request.body; // ReadableStream
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Request.body`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Request/body#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Request.body`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Request/body#browser_compatibility>_

## See also

- `Request.bodyUsed`
