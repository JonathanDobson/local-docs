---
title: AnimationTimeline
slug: Web/API/AnimationTimeline
page-type: web-api-interface
browser-compat: api.AnimationTimeline
---

The `AnimationTimeline` interface of the [Web Animations API](/en-US/docs/Web/API/Web_Animations_API) represents the timeline of an animation. This interface exists to define timeline features, inherited by other timeline types:

- `DocumentTimeline`
- `ScrollTimeline`
- `ViewTimeline`

## Instance properties

- `currentTime` _(read-only)_
  - : Returns the time value in milliseconds for this timeline or `null` if this timeline is inactive.
- `duration` _(read-only)_
  - : Returns the maximum value for this timeline or `null`.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.AnimationTimeline`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/AnimationTimeline#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.AnimationTimeline`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/AnimationTimeline#browser_compatibility>_

## See also

- `DocumentTimeline`, `ScrollTimeline`, `ViewTimeline`
- `Document.timeline`
- [Web Animations API](/en-US/docs/Web/API/Web_Animations_API)
- [CSS scroll-driven animations](/en-US/docs/Web/CSS/Guides/Scroll-driven_animations)
