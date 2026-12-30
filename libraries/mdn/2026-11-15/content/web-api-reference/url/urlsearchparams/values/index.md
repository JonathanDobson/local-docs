---
title: "URLSearchParams: values() method"
short-title: values()
slug: Web/API/URLSearchParams/values
page-type: web-api-instance-method
browser-compat: api.URLSearchParams.values
---

> **Note:** This feature is available in Web Workers.

The **`values()`** method of the `URLsearchParams`
interface returns an `iterator` allowing iteration
through all values contained in this object. The values are strings.

## Syntax

```js-nolint
values()
```

### Parameters

None.

### Return value

Returns an `iterator`.

## Examples

The following example passes a URL search string to the `URLSearchParams` constructor, then uses the iterator returned by `values()` to print the values to the console.

```js
const searchParams = new URLSearchParams("key1=value1&key2=value2");

for (const value of searchParams.values()) {
  console.log(value);
}
```

The result is:

```plain
value1
value2
```

This example does much the same as above, but first casts the iterator into an array.

```js
const searchParams = new URLSearchParams("key1=value1&key2=value2");

console.log(Array.from(searchParams.values()));
```

The result is:

```plain
['value1', 'value2']
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.URLSearchParams.values`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/URLSearchParams/values#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.URLSearchParams.values`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/URLSearchParams/values#browser_compatibility>_

## See also

- The `URL` interface.
