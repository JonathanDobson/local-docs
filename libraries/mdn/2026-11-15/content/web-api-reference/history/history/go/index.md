---
title: "History: go() method"
short-title: go()
slug: Web/API/History/go
page-type: web-api-instance-method
browser-compat: api.History.go
---

The **`go()`** method of the `History` interface loads a specific page from the
session history. You can use it to move forwards and backwards through the history
depending on the value of a parameter.

This method is asynchronous. Add a listener for the
`popstate` event in order to determine when the navigation has completed.

## Syntax

```js-nolint
go()
go(delta)
```

### Parameters

- `delta` _(optional)_
  - : The position in the history to which you want to move, relative to the current page.
    A negative value moves backwards, a positive value moves forwards. So, for example,
    `history.go(2)` moves forward two pages and `history.go(-2)`
    moves back two pages. If no value is passed or if `delta` equals 0, it has
    the same result as calling `location.reload()`.

### Return value

None (`undefined`).

### Exceptions

- `SecurityError` `DOMException`
  - : Thrown if the associated document is not fully active. Browsers also throttle navigations and may throw this error, generate a warning, or ignore the call if it's called too frequently.

## Examples

To move back one page (the equivalent of calling `back()`):

```js
history.go(-1);
```

To move forward a page, just like calling `forward()`:

```js
history.go(1);
```

To move forward two pages:

```js
history.go(2);
```

To move backwards by two pages:

```js
history.go(-2);
```

And finally, either of the following statements will reload the current page:

```js
history.go();
history.go(0);
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.History.go`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/History/go#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.History.go`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/History/go#browser_compatibility>_

## See also

- `History`
- `back()`
- `forward()`
- `popstate` event
- [Working with the History API](/en-US/docs/Web/API/History_API/Working_with_the_History_API)
