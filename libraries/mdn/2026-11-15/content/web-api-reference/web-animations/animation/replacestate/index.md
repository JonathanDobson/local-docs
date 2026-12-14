---
title: "Animation: replaceState property"
short-title: replaceState
slug: Web/API/Animation/replaceState
page-type: web-api-instance-property
browser-compat: api.Animation.replaceState
---

The read-only **`Animation.replaceState`** property of the [Web Animations API](/en-US/docs/Web/API/Web_Animations_API) indicates whether the animation has been [removed by the browser automatically](/en-US/docs/Web/API/Web_Animations_API/Using_the_Web_Animations_API#automatically_removing_filling_animations) after being replaced by another animation.

## Value

A string that represents the replace state of the animation. The value can be one of:

- `active`
  - : The initial value of the animation's replace state when the animation is created.
- `persisted`
  - : The animation has been explicitly persisted by invoking `Animation.persist()` on it.
- `removed`
  - : The animation has been removed by the browser automatically.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Animation.replaceState`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Animation/replaceState#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Animation.replaceState`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Animation/replaceState#browser_compatibility>_

## See also

- [Web Animations API](/en-US/docs/Web/API/Web_Animations_API)
- `Animation`
- `remove` event
- `Animation.persist()`
