---
title: "Response: redirect() static method"
short-title: redirect()
slug: Web/API/Response/redirect_static
page-type: web-api-static-method
browser-compat: api.Response.redirect_static
---

> **Note:** This feature is available in Web Workers.

The **`redirect()`** static method of the `Response` interface returns a `Response` resulting in a redirect to the specified URL.

> [!NOTE]
> This can be used alongside the [ServiceWorker API](/en-US/docs/Web/API/Service_Worker_API).
> A controlling service worker could intercept a page's request and redirect it as desired.
> This will actually lead to a real redirect if a service worker sends it upstream.

## Syntax

```js-nolint
Response.redirect(url)
Response.redirect(url, status)
```

### Parameters

- `url`
  - : The URL that the new response is to originate from.
- `status` _(optional)_
  - : An optional number indicating the status code for the response: one of `301`, `302`, `303`, `307`, or `308`. If omitted, `302 Found` is used by default.

### Return value

A `Response` object.

### Exceptions

- `RangeError`
  - : The specified status is not a redirect status.
- `TypeError`
  - : The specified URL is invalid.

## Examples

```js
Response.redirect("https://www.example.com", 302);
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Response.redirect_static`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Response/redirect_static#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Response.redirect_static`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Response/redirect_static#browser_compatibility>_

## See also

- [ServiceWorker API](/en-US/docs/Web/API/Service_Worker_API)
- [HTTP access control (CORS)](/en-US/docs/Web/HTTP/Guides/CORS)
- [HTTP](/en-US/docs/Web/HTTP)
