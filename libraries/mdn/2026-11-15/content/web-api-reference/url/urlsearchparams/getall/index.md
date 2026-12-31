---
title: "URLSearchParams: getAll() method"
short-title: getAll()
slug: Web/API/URLSearchParams/getAll
page-type: web-api-instance-method
browser-compat: api.URLSearchParams.getAll
---

> **Note:** This feature is available in Web Workers.

The **`getAll()`** method of the `URLSearchParams`
interface returns all the values associated with a given search parameter as an array.

## Syntax

```js-nolint
getAll(name)
```

### Parameters

- `name`
  - : The name of the parameter to return.

### Return value

An array of strings, which may be empty if no values for the given parameter are found.

## Examples

```js
const url = new URL("https://example.com?foo=1&bar=2");
const params = new URLSearchParams(url.search);

// Add a second foo parameter.
params.append("foo", 4);

console.log(params.getAll("foo")); // ["1", "4"]
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.URLSearchParams.getAll`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/URLSearchParams/getAll#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.URLSearchParams.getAll`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/URLSearchParams/getAll#browser_compatibility>_
