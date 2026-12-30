---
title: "URL: toString() method"
short-title: toString()
slug: Web/API/URL/toString
page-type: web-api-instance-method
browser-compat: api.URL.toString
---

> **Note:** This feature is available in Web Workers.

The **`toString()`** method of the `URL` interface returns a string containing the whole URL, which is the same value as `URL.href`.

## Syntax

```js-nolint
toString()
```

### Parameters

None.

### Return value

A string.

## Examples

```js
const url = new URL(
  "https://developer.mozilla.org/en-US/docs/Web/API/URL/toString",
);
url.toString(); // should return the URL as a string
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.URL.toString`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/URL/toString#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.URL.toString`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/URL/toString#browser_compatibility>_

## See also

- The `URL` interface it belongs to.
