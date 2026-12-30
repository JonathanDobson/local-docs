---
title: "URLSearchParams: forEach() method"
short-title: forEach()
slug: Web/API/URLSearchParams/forEach
page-type: web-api-instance-method
browser-compat: api.URLSearchParams.forEach
---

> **Note:** This feature is available in Web Workers.

The **`forEach()`** method of the
`URLSearchParams` interface allows iteration through all values contained
in this object via a callback function.

## Syntax

```js-nolint
forEach(callback)
forEach(callback, thisArg)
```

### Parameters

- `callback`
  - : Function to execute on each element, which is passed the following arguments:
    - `value`
      - : The value of the current entry being processed in the `URLSearchParams` object.
    - `key`
      - : The key of the current entry being processed in the `URLSearchParams` object.
    - `searchParams`
      - : The `URLSearchParams` object the `forEach()` was called upon.

- `thisArg` _(optional)_
  - : Value to use as `this` when executing `callback`.

### Return value

None (`undefined`).

## Examples

```js
// Create a test URLSearchParams object
const searchParams = new URLSearchParams("key1=value1&key2=value2");

// Log the values
searchParams.forEach((value, key) => {
  console.log(value, key);
});
```

The result is:

```plain
value1 key1
value2 key2
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.URLSearchParams.forEach`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/URLSearchParams/forEach#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.URLSearchParams.forEach`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/URLSearchParams/forEach#browser_compatibility>_

## See also

- The `URL` interface.
