---
title: "Request: formData() method"
short-title: formData()
slug: Web/API/Request/formData
page-type: web-api-instance-method
browser-compat: api.Request.formData
---

> **Note:** This feature is available in Web Workers.

The **`formData()`** method of the `Request` interface
reads the request body and returns it as a promise that resolves with a `FormData` object.

## Syntax

```js-nolint
formData()
```

### Parameters

None.

### Return value

A `Promise` that resolves with a `FormData` object.

### Exceptions

- `TypeError`
  - : Thrown for one of the following reasons:
    - The request body is [disturbed or locked](/en-US/docs/Web/API/Fetch_API/Using_Fetch#locked_and_disturbed_streams).
    - There was an error decoding the body content (for example, because the `Content-Encoding` header is incorrect).
    - The MIME type of the body cannot be determined from the `Content-Type` headers included in the request, or is not `application/x-www-form-urlencoded` or `multipart/form-data`.
    - The body cannot be parsed as a `FormData` object.

## Examples

```js
const formData = new FormData();
const fileField = document.querySelector('input[type="file"]');

formData.append("username", "abc123");
formData.append("avatar", fileField.files[0]);

const request = new Request("/myEndpoint", {
  method: "POST",
  body: formData,
});

request.formData().then((data) => {
  // do something with the formdata sent in the request
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Request.formData`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Request/formData#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Request.formData`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Request/formData#browser_compatibility>_

## See also

- `Response.formData()`
