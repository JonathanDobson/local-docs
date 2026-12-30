---
title: "AbortSignal: abort() static method"
short-title: abort()
slug: Web/API/AbortSignal/abort_static
page-type: web-api-static-method
browser-compat: api.AbortSignal.abort_static
---

> **Note:** This feature is available in Web Workers.

The **`AbortSignal.abort()`** static method returns an `AbortSignal` that is already set as aborted (and which does not trigger an `abort` event).

This is shorthand for the following code:

```js
const controller = new AbortController();
controller.abort();
return controller.signal;
```

This could, for example, be passed to a fetch method in order to run its abort logic (i.e., it may be that code is organized such that the abort logic should be run even if the intended fetch operation has not been started).

> [!NOTE]
> The method is similar in purpose to `Promise.reject`.

## Syntax

```js-nolint
AbortSignal.abort()
AbortSignal.abort(reason)
```

### Parameters

- `reason`
  - : The reason why the operation was aborted, which can be any JavaScript value.
    If not specified, the reason is set to "AbortError" `DOMException`.

### Return value

An `AbortSignal` instance with the `AbortSignal.aborted` property set to `true`, and `AbortSignal.reason` set to the specified or default reason value.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.AbortSignal.abort_static`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/abort_static#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.AbortSignal.abort_static`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/abort_static#browser_compatibility>_
