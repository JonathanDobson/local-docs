---
title: "URL: password property"
short-title: password
slug: Web/API/URL/password
page-type: web-api-instance-property
browser-compat: api.URL.password
---

> **Note:** This feature is available in Web Workers.

The **`password`** property of the `URL` interface is a string containing the password component of the URL. If the URL does not have a password, this property contains an empty string, `""`.

This property can be set to change the password of the URL. If the URL has no `host` or its scheme is `file:`, then setting this property has no effect.

The password is percent-encoded when setting but not percent-decoded when reading.

## Value

A string.

## Examples

```js
const url = new URL(
  "https://anonymous:flabada@developer.mozilla.org/en-US/docs/Web/API/URL/password",
);
console.log(url.password); // Logs "flabada"
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.URL.password`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/URL/password#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.URL.password`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/URL/password#browser_compatibility>_

## See also

- The `URL` interface it belongs to.
