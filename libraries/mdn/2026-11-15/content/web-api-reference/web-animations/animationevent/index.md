---
title: AnimationEvent
slug: Web/API/AnimationEvent
page-type: web-api-interface
browser-compat: api.AnimationEvent
---

The **`AnimationEvent`** interface represents events providing information related to [animations](/en-US/docs/Web/CSS/Guides/Animations/Using).

## Constructor

- `AnimationEvent()`
  - : Creates an `AnimationEvent` event with the given parameters.

## Instance properties

_Also inherits properties from its parent `Event`_.

- `AnimationEvent.animation` _(read-only)_
  - : A `CSSAnimation` read-only property representing the animation associated with the event.
- `AnimationEvent.animationName` _(read-only)_
  - : A string containing the value of the `animation-name` that generated the animation.
- `AnimationEvent.elapsedTime` _(read-only)_
  - : A `float` giving the amount of time the animation has been running, in seconds, when this event fired, excluding any time the animation was paused. For an `animationstart` event, `elapsedTime` is `0.0` unless there was a negative value for `animation-delay`, in which case the event will be fired with `elapsedTime` containing `(-1 * delay)`.
- `AnimationEvent.pseudoElement` _(read-only)_
  - : A string, starting with `'::'`, containing the name of the [pseudo-element](/en-US/docs/Web/CSS/Reference/Selectors/Pseudo-elements) the animation runs on. If the animation doesn't run on a pseudo-element but on the element, an empty string: `''`.

## Instance methods

_Inherits methods from its parent, `Event`_.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.AnimationEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/AnimationEvent#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.AnimationEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/AnimationEvent#browser_compatibility>_

## See also

- [Using CSS animations](/en-US/docs/Web/CSS/Guides/Animations/Using)
- Animation-related CSS properties and at-rules: `animation`, `animation-composition`, `animation-delay`, `animation-direction`, `animation-duration`, `animation-fill-mode`, `animation-iteration-count`, `animation-name`, `animation-play-state`, `animation-timing-function`, `@keyframes`.
