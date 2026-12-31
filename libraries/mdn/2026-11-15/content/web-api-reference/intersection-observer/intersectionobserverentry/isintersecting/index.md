---
title: "IntersectionObserverEntry: isIntersecting property"
short-title: isIntersecting
slug: Web/API/IntersectionObserverEntry/isIntersecting
page-type: web-api-instance-property
browser-compat: api.IntersectionObserverEntry.isIntersecting
---

The **`isIntersecting`** read-only property of the `IntersectionObserverEntry` interface is a Boolean value which is `true` if the target element intersects with the intersection observer's root.

If this is `true`, then, the `IntersectionObserverEntry` describes a transition into a state of intersection; if it's `false`, then you know the transition is from intersecting to not-intersecting.

## Value

A Boolean value which indicates whether the `target` element has transitioned into a state of intersection (`true`) or out of a state of intersection (`false`).

## Examples

In this simple example, an intersection callback is used to update a counter of how many targeted elements are currently intersecting with the intersection root.

```js
function intersectionCallback(entries) {
  entries.forEach((entry) => {
    if (entry.isIntersecting) {
      intersectingCount += 1;
    } else {
      intersectingCount -= 1;
    }
  });
}
```

To see a more concrete example, take a look at [Handling intersection changes](/en-US/docs/Web/API/Intersection_Observer_API/Timing_element_visibility#handling_intersection_changes).

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.IntersectionObserverEntry.isIntersecting`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/isIntersecting#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.IntersectionObserverEntry.isIntersecting`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/isIntersecting#browser_compatibility>_
