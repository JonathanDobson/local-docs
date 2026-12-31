---
title: "ViewTransition: transitionRoot property"
short-title: transitionRoot
slug: Web/API/ViewTransition/transitionRoot
page-type: web-api-instance-property
status:
  - experimental
browser-compat: api.ViewTransition.transitionRoot
---

> **Experimental:** this is an experimental technology. Check browser compatibility before using it in production.

The **`transitionRoot`** read-only property of the `ViewTransition` interface is a reference to the root `Element` of the [view transition](/en-US/docs/Web/API/View_Transition_API/Using) scope.

## Value

An `Element`.

- For document-scoped view transitions, `transitionRoot` is a reference to the `Document.documentElement` property, which for standard web documents is a reference to the `<html>` element.
- For [element-scoped view transitions](/en-US/docs/Web/API/View_Transition_API/Using_element-scoped), `transitionRoot` is a reference to the `Element` that `startViewTransition()` was called on to create the view transition.

## Examples

### Basic usage

This snippet shows how to use `transitionRoot` to retrieve a reference to the element the view transition was created on.

```js
const myElement = document.querySelector(".my-element");

// ...

function handleVT() {
  const vt = myElement.startViewTransition(() => {
    updateDOMSomehow();
  });

  // ...

  // Returns reference to myElement
  vt.transitionRoot;
}
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ViewTransition.transitionRoot`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ViewTransition/transitionRoot#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ViewTransition.transitionRoot`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ViewTransition/transitionRoot#browser_compatibility>_

## See also

- `ViewTransitionTypeSet`
- [View Transition API](/en-US/docs/Web/API/View_Transition_API)
- [Using the View Transition API](/en-US/docs/Web/API/View_Transition_API/Using)
- [Using element-scoped view transitions](/en-US/docs/Web/API/View_Transition_API/Using_element-scoped)
