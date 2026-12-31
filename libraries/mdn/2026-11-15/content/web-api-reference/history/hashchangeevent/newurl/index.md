---
title: "HashChangeEvent: newURL property"
short-title: newURL
slug: Web/API/HashChangeEvent/newURL
page-type: web-api-instance-property
browser-compat: api.HashChangeEvent.newURL
---

The **`newURL`** read-only property of the
`HashChangeEvent` interface returns the new URL to which the window is
navigating.

## Value

A string.

## Examples

```js
window.addEventListener("hashchange", (event) => {
  console.log(`Hash changed to ${event.newURL}`);
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HashChangeEvent.newURL`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HashChangeEvent/newURL#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HashChangeEvent.newURL`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HashChangeEvent/newURL#browser_compatibility>_
