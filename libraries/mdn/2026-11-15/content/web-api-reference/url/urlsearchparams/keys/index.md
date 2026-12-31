---
title: "URLSearchParams: keys() method"
short-title: keys()
slug: Web/API/URLSearchParams/keys
page-type: web-api-instance-method
browser-compat: api.URLSearchParams.keys
---

> **Note:** This feature is available in Web Workers.

The **`keys()`** method of the `URLSearchParams`
interface returns an `iterator` allowing iteration
through all keys contained in this object. The keys are strings.

## Syntax

```js-nolint
keys()
```

### Parameters

None.

### Return value

Returns an `iterator`.

## Examples

```js
// Create a test URLSearchParams object
const searchParams = new URLSearchParams("key1=value1&key2=value2");

// Display the keys
for (const key of searchParams.keys()) {
  console.log(key);
}
```

The result is:

```plain
key1
key2
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.URLSearchParams.keys`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/URLSearchParams/keys#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.URLSearchParams.keys`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/URLSearchParams/keys#browser_compatibility>_

## See also

- The `URL` interface.
