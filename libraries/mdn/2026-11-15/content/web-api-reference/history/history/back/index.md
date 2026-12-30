---
title: "History: back() method"
short-title: back()
slug: Web/API/History/back
page-type: web-api-instance-method
browser-compat: api.History.back
---

The **`back()`** method of the `History` interface causes
the browser to move back one page in the session history.

It has the same
effect as calling `history.go(-1)`. If there is no previous
page, this method call does nothing.

This method is asynchronous. Add a listener for the
`popstate` event in order to determine when the navigation has completed.

## Syntax

```js-nolint
back()
```

### Parameters

None.

### Return value

None (`undefined`).

### Exceptions

- `SecurityError` `DOMException`
  - : Thrown if the associated document is not fully active. Browsers also throttle navigations and may throw this error, generate a warning, or ignore the call if it's called too frequently.

## Examples

The following short example causes a button on the page to navigate back one entry in
the session history.

### HTML

```html
<button id="go-back">Go back!</button>
```

### JavaScript

```js
document.getElementById("go-back").addEventListener("click", () => {
  history.back();
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.History.back`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/History/back#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.History.back`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/History/back#browser_compatibility>_

## See also

- `History`
- [Working with the History API](/en-US/docs/Web/API/History_API/Working_with_the_History_API)
