---
title: "Response: statusText property"
short-title: statusText
slug: Web/API/Response/statusText
page-type: web-api-instance-property
browser-compat: api.Response.statusText
---

> **Note:** This feature is available in Web Workers.

The **`statusText`** read-only property of the `Response` interface contains the status message corresponding to the HTTP status code in `Response.status`.

For example, this would be `OK` for a status code `200`, `Continue` for `100`, `Not Found` for `404`.

## Value

A `String` containing the HTTP status message associated with the response.
The default value is "".

See [HTTP response status codes](/en-US/docs/Web/HTTP/Reference/Status) for a list of codes and their associated status messages.
Note that HTTP/2 [does not support](https://fetch.spec.whatwg.org/#concept-response-status-message) status messages.

## Examples

In our [Fetch Response example](https://github.com/mdn/dom-examples/tree/main/fetch/fetch-response) (see [Fetch Response live](https://mdn.github.io/dom-examples/fetch/fetch-response/)) we create a new `Request` object using the `Request()` constructor, passing it a JPG path.
We then fetch this request using `fetch()`, extract a blob from the response using `Response.blob`, create an object URL out of it using `URL.createObjectURL()`, and display this in an `<img>`.

Note that at the top of the `fetch()` block we log the response `statusText` value to the console.

```js
const myImage = document.querySelector("img");

const myRequest = new Request("flowers.jpg");

fetch(myRequest)
  .then((response) => {
    console.log("response.statusText =", response.statusText); // response.statusText = "OK"
    return response.blob();
  })
  .then((myBlob) => {
    const objectURL = URL.createObjectURL(myBlob);
    myImage.src = objectURL;
  });
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Response.statusText`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Response/statusText#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Response.statusText`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Response/statusText#browser_compatibility>_

## See also

- [ServiceWorker API](/en-US/docs/Web/API/Service_Worker_API)
- [HTTP access control (CORS)](/en-US/docs/Web/HTTP/Guides/CORS)
- [HTTP](/en-US/docs/Web/HTTP)
