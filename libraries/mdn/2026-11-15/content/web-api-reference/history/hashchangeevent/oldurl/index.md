---
title: "HashChangeEvent: oldURL property"
short-title: oldURL
slug: Web/API/HashChangeEvent/oldURL
page-type: web-api-instance-property
browser-compat: api.HashChangeEvent.oldURL
---

The **`oldURL`** read-only property of the
`HashChangeEvent` interface returns the previous URL from which the window
was navigated.

## Value

A string.

## Examples

```js
window.addEventListener("hashchange", (event) => {
  console.log(`Hash changed from ${event.oldURL}`);
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HashChangeEvent.oldURL`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HashChangeEvent/oldURL#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HashChangeEvent.oldURL`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HashChangeEvent/oldURL#browser_compatibility>_
