---
title: "URLSearchParams: entries() method"
short-title: entries()
slug: Web/API/URLSearchParams/entries
page-type: web-api-instance-method
browser-compat: api.URLSearchParams.entries
---

> **Note:** This feature is available in Web Workers.

The **`entries()`** method of the
`URLSearchParams` interface returns an
`iterator` allowing iteration through all key/value
pairs contained in this object. The iterator returns key/value pairs in the same order as they appear in the query string. The key and value of each pair are strings.

## Syntax

```js-nolint
entries()
```

### Parameters

None.

### Return value

Returns an `iterator`.

## Examples

```js
// Create a test URLSearchParams object
const searchParams = new URLSearchParams("key1=value1&key2=value2");

// Display the key/value pairs
for (const [key, value] of searchParams.entries()) {
  console.log(`${key}, ${value}`);
}
```

The result is:

```plain
key1, value1
key2, value2
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.URLSearchParams.entries`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/URLSearchParams/entries#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.URLSearchParams.entries`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/URLSearchParams/entries#browser_compatibility>_

## See also

- The `URL` interface.
