---
title: "IntersectionObserverEntry: IntersectionObserverEntry() constructor"
short-title: IntersectionObserverEntry()
slug: Web/API/IntersectionObserverEntry/IntersectionObserverEntry
page-type: web-api-constructor
status:
  - experimental
browser-compat: api.IntersectionObserverEntry.IntersectionObserverEntry
---

> **Experimental:** this is an experimental technology. Check browser compatibility before using it in production.

The **`IntersectionObserverEntry()`** constructor creates and returns a new `IntersectionObserverEntry` object.

> [!NOTE]
> In typical usage, you don't need to call this constructor yourself. `IntersectionObserverEntry` objects are created automatically by the browser and delivered to the `IntersectionObserver` callback when an intersection is observed, or returned by `IntersectionObserver.takeRecords()`.

## Syntax

```js-nolint
new IntersectionObserverEntry(intersectionObserverEntryInit)
```

### Parameters

- `intersectionObserverEntryInit`
  - : An object with the following properties, all of which are required:
    - `boundingClientRect`
      - : An object specifying the location and dimensions of the target element's bounding rectangle, with `x`, `y`, `width`, and `height` properties. This corresponds to the rectangle returned by `Element.getBoundingClientRect()`.
    - `intersectionRatio`
      - : A number representing the ratio of the `intersectionRect` area to the `boundingClientRect` area. If the `boundingClientRect` area is zero, this is 1 if `isIntersecting` is `true`, and 0 if not.
    - `intersectionRect`
      - : An object specifying the location and dimensions of the target's visible area within the root's intersection rectangle, with `x`, `y`, `width`, and `height` properties.
    - `isIntersecting`
      - : A boolean value which is `true` if the target element intersects with the intersection observer's root, or `false` otherwise.
    - `isVisible`
      - : A boolean value which is `true` if the target element has been determined to be fully visible and unoccluded, with no visual effects that would alter its display on screen. A value of `false` means either that the target has compromised visibility, or that this determination could not be made.
    - `rootBounds`
      - : An object specifying the location and dimensions of the root's intersection rectangle, with `x`, `y`, `width`, and `height` properties, or `null`.
    - `target`
      - : The `Element` whose intersection with the root changed.
    - `time`
      - : A `DOMHighResTimeStamp` indicating the time at which the intersection was recorded, relative to the `IntersectionObserver`'s [time origin](/en-US/docs/Web/API/Performance/timeOrigin).

### Return value

A new `IntersectionObserverEntry` object whose properties are initialized to the values specified in `intersectionObserverEntryInit`.

## Examples

### Creating an IntersectionObserverEntry

This example creates a basic `IntersectionObserverEntry` describing a fully visible element. While you can construct an entry manually like this, in practice these objects are created by the browser and passed to your `IntersectionObserver` callback automatically.

```js
const entry = new IntersectionObserverEntry({
  time: performance.now(),
  rootBounds: { x: 0, y: 0, width: 1024, height: 768 },
  boundingClientRect: { x: 10, y: 20, width: 200, height: 100 },
  intersectionRect: { x: 10, y: 20, width: 200, height: 100 },
  isIntersecting: true,
  isVisible: false,
  intersectionRatio: 1.0,
  target: document.body,
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.IntersectionObserverEntry.IntersectionObserverEntry`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/IntersectionObserverEntry#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.IntersectionObserverEntry.IntersectionObserverEntry`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/IntersectionObserverEntry#browser_compatibility>_

## See also

- `IntersectionObserverEntry`
- `IntersectionObserver`
- [Intersection Observer API](/en-US/docs/Web/API/Intersection_Observer_API)
