---
title: "URL: protocol property"
short-title: protocol
slug: Web/API/URL/protocol
page-type: web-api-instance-property
browser-compat: api.URL.protocol
---

> **Note:** This feature is available in Web Workers.

The **`protocol`** property of the `URL` interface is a string containing the protocol or scheme of the URL, including the final `":"`.

This property can be set to change the protocol of the URL. A `":"` is appended to the provided string if not provided. The provided scheme has to be compatible with the rest of the URL to be considered valid.

## Value

A string.

## Examples

```js
const url = new URL(
  "https://developer.mozilla.org/en-US/docs/Web/API/URL/protocol",
);
console.log(url.protocol); // Logs "https:"
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.URL.protocol`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/URL/protocol#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.URL.protocol`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/URL/protocol#browser_compatibility>_

## See also

- The `URL` interface it belongs to.
