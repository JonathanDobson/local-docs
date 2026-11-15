---
title: Request
slug: Web/API/Request
page-type: web-api-interface
browser-compat: api.Request
---

> **Note:** This feature is available in Web Workers.

The **`Request`** interface of the [Fetch API](/en-US/docs/Web/API/Fetch_API) represents a resource request.

You can create a new `Request` object using the `Request()` constructor, but you are more likely to encounter a `Request` object being returned as the result of another API operation, such as a service worker `FetchEvent.request`.

## Constructor

- `Request()`
  - : Creates a new `Request` object.

## Instance properties

- `Request.body` _(read-only)_
  - : A `ReadableStream` of the body contents.
- `Request.bodyUsed` _(read-only)_
  - : Stores `true` or `false` to indicate whether or not the body has been used in a request yet.
- `Request.cache` _(read-only)_
  - : Contains the cache mode of the request (e.g., `default`, `reload`, `no-cache`).
- `Request.credentials` _(read-only)_
  - : Contains a value controlling whether credentials should be included with the request (e.g., `omit`, `same-origin`, `include`). The default is `same-origin`.
- `Request.destination` _(read-only)_
  - : A string describing the type of content being requested.
- `Request.duplex` _(read-only)_
  - : The duplex mode of the request, which determines whether the browser must send the entire request before processing the response.
- `Request.headers` _(read-only)_
  - : Contains the associated `Headers` object of the request.
- `Request.integrity` _(read-only)_
  - : Contains the [subresource integrity](/en-US/docs/Web/Security/Defenses/Subresource_Integrity) value of the request (e.g., `sha256-BpfBw7ivV8q2jLiT13fxDYAe2tJllusRSZ273h2nFSE=`).
- `Request.isHistoryNavigation` _(read-only)_
  - : A boolean indicating whether the request is a history navigation.
- `Request.isReloadNavigation` _(read-only)_ _(experimental)_
  - : A boolean indicating whether the request is a user-triggered reload.
- `Request.keepalive` _(read-only)_
  - : Contains the request's `keepalive` setting (`true` or `false`), which indicates whether the browser will keep the associated request alive if the page that initiated it is unloaded before the request is complete.
- `Request.method` _(read-only)_
  - : Contains the request's method (`GET`, `POST`, etc.)
- `Request.mode` _(read-only)_
  - : Contains the mode of the request (e.g., `cors`, `no-cors`, `same-origin`, `navigate`.)
- `Request.redirect` _(read-only)_
  - : Contains the mode for how redirects are handled. It may be one of `follow`, `error`, or `manual`.
- `Request.referrer` _(read-only)_
  - : Contains the referrer of the request (e.g., `client`).
- `Request.referrerPolicy` _(read-only)_
  - : Contains the referrer policy of the request (e.g., `no-referrer`).
- `Request.signal` _(read-only)_
  - : Returns the `AbortSignal` associated with the request.
- `Request.targetAddressSpace` _(read-only)_ _(experimental)_
  - : Returns the request's target address space, which indicates whether it is a loopback, local, or public request.
- `Request.url` _(read-only)_
  - : Contains the URL of the request.

## Instance methods

- `Request.arrayBuffer()`
  - : Returns a promise that resolves with an `ArrayBuffer` representation of the request body.
- `Request.blob()`
  - : Returns a promise that resolves with a `Blob` representation of the request body.
- `Request.bytes()`
  - : Returns a promise that resolves with a `Uint8Array` representation of the request body.
- `Request.clone()`
  - : Creates a copy of the current `Request` object.
- `Request.formData()`
  - : Returns a promise that resolves with a `FormData` representation of the request body.
- `Request.json()`
  - : Returns a promise that resolves with the result of parsing the request body as `JSON`.
- `Request.text()`
  - : Returns a promise that resolves with a text representation of the request body.
- `Request.textStream()` _(experimental)_
  - : Returns a `ReadableStream` that can be used to read the contents of the request body in chunks of UTF-8.

> [!NOTE]
> The request body functions can be run only once; subsequent calls will reject with TypeError showing that the body stream has already used.

## Examples

In the following snippet, we create a new request using the `Request()` constructor (for an image file in the same directory as the script), then return some property values of the request:

```js
const request = new Request("https://www.mozilla.org/favicon.ico");

const url = request.url;
const method = request.method;
const credentials = request.credentials;
```

You could then fetch this request by passing the `Request` object in as a parameter to a `fetch()` call, for example:

```js
fetch(request)
  .then((response) => response.blob())
  .then((blob) => {
    image.src = URL.createObjectURL(blob);
  });
```

In the following snippet, we create a new request using the `Request()` constructor with some initial data and body content for an API request which needs a body payload:

```js
const request = new Request("https://example.com", {
  method: "POST",
  body: '{"foo": "bar"}',
});

const url = request.url;
const method = request.method;
const credentials = request.credentials;
const bodyUsed = request.bodyUsed;
```

> [!NOTE]
> The body can only be a `Blob`, an `ArrayBuffer`, a `TypedArray`, a `DataView`, a `FormData`, a `URLSearchParams`, a `ReadableStream`, or a `String` object, as well as a string literal, so for adding a JSON object to the payload you need to stringify that object.

You could then fetch this API request by passing the `Request` object in as a parameter to a `fetch()` call, for example and get the response:

```js
fetch(request)
  .then((response) => {
    if (response.status !== 200) {
      throw new Error("Something went wrong on API server!");
    }
    return response.json();
  })
  .then((response) => {
    console.debug(response);
    // …
  })
  .catch((error) => {
    console.error(error);
  });
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Request`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Request#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Request`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Request#browser_compatibility>_

## See also

- [ServiceWorker API](/en-US/docs/Web/API/Service_Worker_API)
- [HTTP access control (CORS)](/en-US/docs/Web/HTTP/Guides/CORS)
- [HTTP](/en-US/docs/Web/HTTP)
