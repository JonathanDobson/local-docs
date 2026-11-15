---
title: "Response: Response() constructor"
short-title: Response()
slug: Web/API/Response/Response
page-type: web-api-constructor
browser-compat: api.Response.Response
---

> **Note:** This feature is available in Web Workers.

The **`Response()`** constructor creates a new `Response` object.

## Syntax

```js-nolint
new Response()
new Response(body)
new Response(body, options)
```

### Parameters

- `body` _(optional)_
  - : An object defining a body for the response. This can be `null` (which is
    the default value), or one of:
    - `Blob`
    - `ArrayBuffer`
    - `TypedArray`
    - `DataView`
    - `FormData`
    - `ReadableStream`
    - `URLSearchParams`
    - `String`
    - string literal

- `options` _(optional)_
  - : An options object containing any custom settings that you want to apply to the response, or an empty object (which is the default value). The possible options are:
    - `status`
      - : The status code for the response.
        The default value is `200`.
    - `statusText`
      - : The status message associated with the status code, such as `"OK"`.
        The default value is `""`.
    - `headers`
      - : Any headers you want to add to your response, contained within a `Headers` object or object literal of `String` key/value pairs (see [HTTP headers](/en-US/docs/Web/HTTP/Reference/Headers) for a reference).
        By default this is empty.

## Examples

In our [Fetch Response example](https://github.com/mdn/dom-examples/tree/main/fetch/fetch-response) (see [Fetch Response live](https://mdn.github.io/dom-examples/fetch/fetch-response/))
we create a new `Response` object using the constructor, passing it a new `Blob` as a body, and an init object containing a custom `status` and `statusText`:

```js
const myBlob = new Blob();
const myOptions = { status: 200, statusText: "SuperSmashingGreat!" };
const myResponse = new Response(myBlob, myOptions);
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Response.Response`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Response/Response#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Response.Response`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Response/Response#browser_compatibility>_

## See also

- [ServiceWorker API](/en-US/docs/Web/API/Service_Worker_API)
- [HTTP access control (CORS)](/en-US/docs/Web/HTTP/Guides/CORS)
- [HTTP](/en-US/docs/Web/HTTP)
