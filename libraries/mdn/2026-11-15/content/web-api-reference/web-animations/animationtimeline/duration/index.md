---
title: "AnimationTimeline: duration property"
short-title: duration
slug: Web/API/AnimationTimeline/duration
page-type: web-api-instance-property
browser-compat: api.AnimationTimeline.duration
---

The **`duration`** read-only property of the [Web Animations API](/en-US/docs/Web/API/Web_Animations_API)'s `AnimationTimeline` interface returns the maximum value for this timeline or `null`.

Note that the derived interfaces `ViewTimeline` and `ScrollTimeline` always return a duration of 100%, while `DocumentTimeline` has no duration, and returns `null`.

## Value

A number representing the timeline's duration (the maximum value for this timeline) or `null`.

## Examples

### View timeline duration

The `ViewTimeline` always returns a duration of 100% as a `CSSUnitValue`.

```js
const subject = document.querySelector(".subject");
const timeline = new ViewTimeline({
  subject,
  axis: "block",
});

timeline.duration; // CSSUnitValue { value: 100, unit: "percent" }
```

### Scroll timeline duration

The `ScrollTimeline` always returns a duration of 100% as a `CSSUnitValue`.

```js
const timeline = new ScrollTimeline({
  source: document.documentElement,
  axis: "block",
});

timeline.duration; // CSSUnitValue { value: 100, unit: "percent" }
```

### Document timeline duration

The `DocumentTimeline` has no duration.

```js
document.timeline.duration; // null
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.AnimationTimeline.duration`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/AnimationTimeline/duration#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.AnimationTimeline.duration`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/AnimationTimeline/duration#browser_compatibility>_

## See also

- [Web Animations API](/en-US/docs/Web/API/Web_Animations_API)
- `AnimationTimeline`
- `DocumentTimeline` inherits this property
- `ScrollTimeline` inherits this property
- `ViewTimeline` inherits this property
