---
title: "URL: href property"
short-title: href
slug: Web/API/URL/href
page-type: web-api-instance-property
browser-compat: api.URL.href
---

> **Note:** This feature is available in Web Workers.

The **`href`** property of the `URL` interface is
a string containing the whole URL.

## Value

A string.

## Examples

### Full URL with path

```js
const url = new URL(
  "https://developer.mozilla.org/en-US/docs/Web/API/URL/href",
);
console.log(url.href); // https://developer.mozilla.org/en-US/docs/Web/API/URL/href
```

### Origin-only URL

For [hierarchical schemes](https://www.rfc-editor.org/info/rfc3986/#section-1.2.3) such as `https:`, the pathname must always be non-empty. When the URL has no path (for example, only an origin), the URL parser sets the pathname to `"/"`, so `href` includes a trailing slash. See the `pathname` property for more details.

```js
const url = new URL("https://developer.mozilla.org");
console.log(url.href); // https://developer.mozilla.org/
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.URL.href`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/URL/href#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.URL.href`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/URL/href#browser_compatibility>_

## See also

- The `URL` interface it belongs to.
- `URL.pathname`
