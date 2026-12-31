---
title: "URL: username property"
short-title: username
slug: Web/API/URL/username
page-type: web-api-instance-property
browser-compat: api.URL.username
---

> **Note:** This feature is available in Web Workers.

The **`username`** property of the `URL` interface is a string containing the username component of the URL. If the URL does not have a username, this property contains an empty string, `""`.

This property can be set to change the username of the URL. If the URL has no `host` or its scheme is `file:`, then setting this property has no effect.

The username is percent-encoded when setting but not percent-decoded when reading.

## Value

A string.

## Examples

```js
const url = new URL(
  "https://anonymous:flabada@developer.mozilla.org/en-US/docs/Web/API/URL/username",
);
console.log(url.username); // Logs "anonymous"
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.URL.username`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/URL/username#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.URL.username`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/URL/username#browser_compatibility>_

## See also

- The `URL` interface it belongs to.
