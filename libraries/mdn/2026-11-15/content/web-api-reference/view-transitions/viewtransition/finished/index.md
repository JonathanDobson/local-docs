---
title: "ViewTransition: finished property"
short-title: finished
slug: Web/API/ViewTransition/finished
page-type: web-api-instance-property
browser-compat: api.ViewTransition.finished
---

The **`finished`** read-only property of the
`ViewTransition` interface is a `Promise` that fulfills once the transition animation is finished, and the new page view is visible and interactive to the user.

`finished` will only reject in the case of a same-document (SPA) transition, if the callback passed to `document.startViewTransition()` throws or returns a promise that rejects. This would indicate that the new state of the page wasn't created.

If a transition animation fails to start or is skipped during the transition using `ViewTransition.skipTransition()`, the end state is still reached therefore `finished` will still fulfill.

## Value

A Promise.

## Examples

### Different transitions for different navigations

Sometimes certain navigations will require specifically tailored transitions, for example, a "back" navigation may want a different transition to a "forward" navigation. The best way to handle such cases is to set a class name on the `<html>` element, handle the transition — applying the correct animation using a tailored selector — and then remove the class name once the transition is finished.

```js
async function handleTransition() {
  if (isBackNavigation) {
    document.documentElement.classList.add("back-transition");
  }

  const transition = document.startViewTransition(() =>
    updateTheDOMSomehow(data),
  );

  try {
    await transition.finished;
  } finally {
    document.documentElement.classList.remove("back-transition");
  }
}
```

> [!NOTE]
> `isBackNavigation` isn't a built-in feature; it's a theoretical function that could be implemented using the [Navigation API](/en-US/docs/Web/API/Navigation_API) or similar.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ViewTransition.finished`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ViewTransition/finished#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ViewTransition.finished`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ViewTransition/finished#browser_compatibility>_

## See also

- [Smooth transitions with the View Transition API](https://developer.chrome.com/docs/web-platform/view-transitions/)
