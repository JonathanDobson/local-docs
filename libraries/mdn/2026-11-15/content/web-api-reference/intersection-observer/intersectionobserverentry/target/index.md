---
title: "IntersectionObserverEntry: target property"
short-title: target
slug: Web/API/IntersectionObserverEntry/target
page-type: web-api-instance-property
browser-compat: api.IntersectionObserverEntry.target
---

The **`target`** read-only property of the `IntersectionObserverEntry` interface indicates which targeted `Element` has changed its amount of intersection with the intersection root.

## Value

The `IntersectionObserverEntry`'s `target` property specifies which `Element` previously targeted by calling `IntersectionObserver.observe()` experienced a change in intersection with the root.

## Examples

In this simple example, each targeted element's `opacity` is set to its `intersectionRatio`.

```js
function intersectionCallback(entries) {
  entries.forEach((entry) => {
    entry.target.style.opacity = entry.intersectionRatio;
  });
}
```

To see a more concrete example, take a look at [Handling intersection changes](/en-US/docs/Web/API/Intersection_Observer_API/Timing_element_visibility#handling_intersection_changes).

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.IntersectionObserverEntry.target`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/target#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.IntersectionObserverEntry.target`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/target#browser_compatibility>_
