---
title: "ViewTransition: updateCallbackDone property"
short-title: updateCallbackDone
slug: Web/API/ViewTransition/updateCallbackDone
page-type: web-api-instance-property
browser-compat: api.ViewTransition.updateCallbackDone
---

The **`updateCallbackDone`** read-only property of the
`ViewTransition` interface is a `Promise` that fulfills when the promise returned by the `document.startViewTransition()` method's callback fulfills, or rejects when it rejects.

`updateCallbackDone` is useful when you don't care about the success/failure of a same-document (SPA) view transition animation, and just want to know if and when the DOM is updated.

> [!NOTE]
> In the case of a cross-document (MPA) view transition, the `updateCallbackDone` promise of the associated `ViewTransition` is automatically fulfilled.

## Value

A Promise.

## Examples

```js
// start new SPA view transition
const transition = document.startViewTransition(() => displayNewImage());

transition.updateCallbackDone.then(() => {
  // Respond to the DOM being updated successfully
});
```

See [Transitions as an enhancement](https://developer.chrome.com/docs/web-platform/view-transitions/#transitions-as-an-enhancement) for a useful example.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ViewTransition.updateCallbackDone`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ViewTransition/updateCallbackDone#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ViewTransition.updateCallbackDone`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ViewTransition/updateCallbackDone#browser_compatibility>_

## See also

- [Smooth transitions with the View Transition API](https://developer.chrome.com/docs/web-platform/view-transitions/)
