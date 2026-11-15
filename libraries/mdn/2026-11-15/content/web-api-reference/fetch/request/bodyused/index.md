---
title: "Request: bodyUsed property"
short-title: bodyUsed
slug: Web/API/Request/bodyUsed
page-type: web-api-instance-property
browser-compat: api.Request.bodyUsed
---

> **Note:** This feature is available in Web Workers.

The **`bodyUsed`** read-only property of the
`Request` interface is a boolean value that indicates
whether the request body has been read yet.

## Value

A boolean value.

## Examples

```js
const request = new Request("/myEndpoint", {
  method: "POST",
  body: "Hello world",
});

request.bodyUsed; // false

request.text().then((bodyAsText) => {
  console.log(request.bodyUsed); // true
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Request.bodyUsed`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Request/bodyUsed#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Request.bodyUsed`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Request/bodyUsed#browser_compatibility>_

## See also

- `Request.body`
