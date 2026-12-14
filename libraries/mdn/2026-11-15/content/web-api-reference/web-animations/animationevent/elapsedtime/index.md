---
title: "AnimationEvent: elapsedTime property"
short-title: elapsedTime
slug: Web/API/AnimationEvent/elapsedTime
page-type: web-api-instance-property
browser-compat: api.AnimationEvent.elapsedTime
---

The **`AnimationEvent.elapsedTime`** read-only property is a
`float` giving the amount of time the animation has been running, in seconds,
when this event fired, excluding any time the animation was paused. For an
`animationstart` event,
`elapsedTime` is `0.0` unless there was a negative value for
`animation-delay`, in which case the event will be fired with
`elapsedTime` containing `(-1 * delay)`.

## Value

A `float` giving the amount of time in seconds.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.AnimationEvent.elapsedTime`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/AnimationEvent/elapsedTime#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.AnimationEvent.elapsedTime`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/AnimationEvent/elapsedTime#browser_compatibility>_

## See also

- [Using CSS animations](/en-US/docs/Web/CSS/Guides/Animations/Using)
- Animation-related CSS properties and at-rules: `animation`,
  `animation-delay`, `animation-direction`,
  `animation-duration`, `animation-fill-mode`,
  `animation-iteration-count`, `animation-name`,
  `animation-play-state`, `animation-timing-function`,
  `@keyframes`.
- The `AnimationEvent` interface it belongs to.
