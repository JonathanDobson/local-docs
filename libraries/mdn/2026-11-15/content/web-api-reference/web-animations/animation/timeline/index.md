---
title: "Animation: timeline property"
short-title: timeline
slug: Web/API/Animation/timeline
page-type: web-api-instance-property
browser-compat: api.Animation.timeline
---

The **`Animation.timeline`** property of the `Animation` interface returns or sets the `timeline` associated with this animation. A timeline is a source of time values for synchronization purposes, and is an `AnimationTimeline`-based object. By default, the animation's timeline and the `Document`'s timeline are the same.

## Value

A timeline object to use as the timing source for the animation, or `null` to use the default, which is the `Document`'s timeline.

## Examples

Here we set the animation's timeline to be the same as the document's timeline (this is the default timeline for all animations, by the way):

```js
animation.timeline = document.timeline;
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Animation.timeline`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Animation/timeline#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Animation.timeline`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Animation/timeline#browser_compatibility>_

## See also

- [Web Animations API](/en-US/docs/Web/API/Web_Animations_API)
- `Animation`
- `AnimationTimeline` the parent object all timelines inherit from.
- `DocumentTimeline` the only kind of timeline object available at this time.
- `Document.timeline` is the default timeline all animations are assigned.
