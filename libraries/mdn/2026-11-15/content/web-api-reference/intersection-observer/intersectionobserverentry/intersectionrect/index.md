---
title: "IntersectionObserverEntry: intersectionRect property"
short-title: intersectionRect
slug: Web/API/IntersectionObserverEntry/intersectionRect
page-type: web-api-instance-property
browser-compat: api.IntersectionObserverEntry.intersectionRect
---

The **`intersectionRect`** read-only property of the `IntersectionObserverEntry` interface is a `DOMRectReadOnly` object which describes the smallest rectangle that contains the entire portion of the target element which is currently visible within the intersection root.

## Value

A `DOMRectReadOnly` which describes the part of the target element that's currently visible within the root's intersection rectangle.

This rectangle is computed by taking the intersection of `boundingClientRect` with each of the `target`'s ancestors' clip rectangles, with the exception of the intersection `root` itself.

## Examples

In this simple example, an intersection callback stores the intersection rectangle for later use by the code that draws the target elements' contents, so that only the visible area is redrawn.

```js
function intersectionCallback(entries) {
  entries.forEach((entry) => {
    refreshZones.push({
      element: entry.target,
      rect: entry.intersectionRect,
    });
  });
}
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.IntersectionObserverEntry.intersectionRect`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/intersectionRect#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.IntersectionObserverEntry.intersectionRect`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/intersectionRect#browser_compatibility>_
