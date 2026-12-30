---
title: "ViewTransition: skipTransition() method"
short-title: skipTransition()
slug: Web/API/ViewTransition/skipTransition
page-type: web-api-instance-method
browser-compat: api.ViewTransition.skipTransition
---

The **`skipTransition()`** method of the
`ViewTransition` interface skips the animation part of the view transition, but doesn't skip running the associated view update.

## Syntax

```js-nolint
skipTransition()
```

### Parameters

None.

### Return value

`undefined`.

## Examples

### Skipping an SPA view transition

```js
// start new view transition
const transition = document.startViewTransition(() => displayNewImage());

// skip the animation and just update the DOM
transition.skipTransition();
```

### Skipping an MPA view transition

```js
// Fired on the current (outgoing) page
document.addEventListener("pageswap", (event) => {
  event.viewTransition?.skipTransition();
});

// Fired on the destination (inbound) page
document.addEventListener("pagereveal", (event) => {
  event.viewTransition?.skipTransition();
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ViewTransition.skipTransition`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ViewTransition/skipTransition#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ViewTransition.skipTransition`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ViewTransition/skipTransition#browser_compatibility>_

## See also

- [Smooth transitions with the View Transition API](https://developer.chrome.com/docs/web-platform/view-transitions/)
