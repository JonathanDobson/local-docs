---
title: "AbortSignal: aborted property"
short-title: aborted
slug: Web/API/AbortSignal/aborted
page-type: web-api-instance-property
browser-compat: api.AbortSignal.aborted
---

> **Note:** This feature is available in Web Workers.

The **`aborted`** read-only property returns a value that indicates whether the asynchronous operations the signal is communicating with are aborted (`true`) or not (`false`).

## Value

`true` (aborted) or `false`

## Examples

In the following snippet, we create a new `AbortController` object, and get its `AbortSignal` (available using the `signal` property).
Later on, using the `aborted` property, we check whether or not the signal has been aborted, and send an appropriate log to the console.

```js
const controller = new AbortController();
const signal = controller.signal;

// …

if (signal.aborted) {
  console.log("Request has been aborted");
} else {
  console.log("Request not aborted");
}
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.AbortSignal.aborted`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/aborted#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.AbortSignal.aborted`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/aborted#browser_compatibility>_

## See also

- [Fetch API](/en-US/docs/Web/API/Fetch_API)
