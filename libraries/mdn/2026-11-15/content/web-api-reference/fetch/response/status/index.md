---
title: "Response: status property"
short-title: status
slug: Web/API/Response/status
page-type: web-api-instance-property
browser-compat: api.Response.status
---

> **Note:** This feature is available in Web Workers.

The **`status`** read-only property of the `Response` interface contains the [HTTP status code](/en-US/docs/Web/HTTP/Reference/Status) of the response.

For example, `200` for success or `404` if the resource could not be found.

## Value

An unsigned short number.
This is one of the [HTTP response status codes](/en-US/docs/Web/HTTP/Reference/Status).

A value of `0` is returned for a response whose `type` is `opaque`, `opaqueredirect`, or `error`.

## Examples

In our [Fetch Response example](https://github.com/mdn/dom-examples/tree/main/fetch/fetch-response) (see [Fetch Response live](https://mdn.github.io/dom-examples/fetch/fetch-response/))
we create a new `Request` object using the `Request()` constructor, passing it a JPG path.
We then fetch this request using `fetch()`, extract a blob from the response using `Response.blob`, create an object URL out of it using `URL.createObjectURL()`, and display this in an `<img>`.

Note that at the top of the `fetch()` block we log the response `status` value to the console.

```js
const myImage = document.querySelector("img");

const myRequest = new Request("flowers.jpg");

fetch(myRequest)
  .then((response) => {
    console.log("response.status =", response.status); // response.status = 200
    return response.blob();
  })
  .then((myBlob) => {
    const objectURL = URL.createObjectURL(myBlob);
    myImage.src = objectURL;
  });
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Response.status`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Response/status#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Response.status`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Response/status#browser_compatibility>_

## See also

- [ServiceWorker API](/en-US/docs/Web/API/Service_Worker_API)
- [HTTP access control (CORS)](/en-US/docs/Web/HTTP/Guides/CORS)
- [HTTP](/en-US/docs/Web/HTTP)
