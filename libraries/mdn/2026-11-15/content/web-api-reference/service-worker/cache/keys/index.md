---
title: "Cache: keys() method"
short-title: keys()
slug: Web/API/Cache/keys
page-type: web-api-instance-method
browser-compat: api.Cache.keys
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The **`keys()`** method of the `Cache` interface returns a
`Promise` that resolves to an array of `Request` objects
representing the keys of the `Cache`.

The requests are returned in the same order that they were inserted.

> [!NOTE]
> Requests with duplicate URLs but different headers can be
> returned if their responses have the `VARY` header set on them.

## Syntax

```js-nolint
keys()
keys(request)
keys(request, options)
```

### Parameters

- `request` _(optional)_
  - : The `Request` want to return, if a specific key is desired. This can be
    a `Request` object or a URL.
- `options` _(optional)_
  - : An object whose properties control how matching is done in the `keys`
    operation. The available options are:
    - `ignoreSearch`
      - : A boolean value that specifies whether the
        matching process should ignore the query string in the URL. If set to
        `true`, the `?value=bar` part of
        `https://example.com/?value=bar` would be ignored when performing a match.
        It defaults to `false`.
    - `ignoreMethod`
      - : A boolean value that, when set to
        `true`, prevents matching operations from validating the
        `Request` `HTTP` method (normally only `GET`
        and `HEAD` are allowed.) It defaults to `false`.
    - `ignoreVary`
      - : A boolean value that, when set to
        `true`, tells the matching operation not to perform `VARY`
        header matching. In other words, if the URL matches you will get a match
        regardless of whether the `Response` object has a `VARY`
        header. It defaults to `false`.
    - `cacheName`
      - : A string that represents a specific
        cache to search within. Note that this option is ignored by
        `Cache.keys()`.

### Return value

A `Promise` that resolves to an array of `Request`
objects.

## Examples

```js
caches
  .open("v1")
  .then((cache) => cache.keys())
  .then((keys) => {
    keys.forEach((request, index, array) => {
      cache.delete(request);
    });
  });
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Cache.keys`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Cache/keys#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Cache.keys`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Cache/keys#browser_compatibility>_

## See also

- [Using Service Workers](/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers)
- `Cache`
- `Window.caches` and `WorkerGlobalScope.caches`
