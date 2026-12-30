---
title: "Document: hidden property"
short-title: hidden
slug: Web/API/Document/hidden
page-type: web-api-instance-property
browser-compat: api.Document.hidden
---

The **`Document.hidden`** read-only property returns a Boolean value indicating if the page is considered hidden or not.
This can be used to check whether the document is in the background or in a minimized window, or is otherwise not visible to the user.

The `Document.visibilityState` property provides an alternative way to determine whether the page is hidden.

## Value

A Boolean value, `true` if the page is hidden, and `false` otherwise.

## Examples

```js
document.addEventListener("visibilitychange", () => {
  console.log(document.hidden);
  // Modify behavior…
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Document.hidden`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Document/hidden#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Document.hidden`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Document/hidden#browser_compatibility>_

## See also

- `Document.visibilityState`
