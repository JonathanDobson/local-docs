---
title: IntersectionObserverEntry
slug: Web/API/IntersectionObserverEntry
page-type: web-api-interface
browser-compat: api.IntersectionObserverEntry
---

The **`IntersectionObserverEntry`** interface of the [Intersection Observer API](/en-US/docs/Web/API/Intersection_Observer_API) describes the intersection between the target element and its root container at a specific moment of transition.

Instances of `IntersectionObserverEntry` are delivered to an `IntersectionObserver` callback in its `entries` parameter; otherwise, these objects can only be obtained by calling `IntersectionObserver.takeRecords()`.

## Constructor

- `IntersectionObserverEntry()` _(experimental)_
  - : Creates a new `IntersectionObserverEntry` object.

## Instance properties

- `IntersectionObserverEntry.boundingClientRect` _(read-only)_
  - : Returns the bounds rectangle of the target element as a `DOMRectReadOnly`. The bounds are computed as described in the documentation for `Element.getBoundingClientRect()`.
- `IntersectionObserverEntry.intersectionRatio` _(read-only)_
  - : Returns the ratio of the `intersectionRect` to the `boundingClientRect`.
- `IntersectionObserverEntry.intersectionRect` _(read-only)_
  - : Returns a `DOMRectReadOnly` representing the target's visible area.
- `IntersectionObserverEntry.isIntersecting` _(read-only)_
  - : A Boolean value which is `true` if the target element intersects with the intersection observer's root. If this is `true`, then, the `IntersectionObserverEntry` describes a transition into a state of intersection; if it's `false`, then you know the transition is from intersecting to not-intersecting.
- `IntersectionObserverEntry.rootBounds` _(read-only)_
  - : Returns a `DOMRectReadOnly` for the intersection observer's root.
- `IntersectionObserverEntry.target` _(read-only)_
  - : The `Element` whose intersection with the root changed.
- `IntersectionObserverEntry.time` _(read-only)_
  - : A `DOMHighResTimeStamp` indicating the time at which the intersection was recorded, relative to the `IntersectionObserver`'s [time origin](/en-US/docs/Web/API/Performance/timeOrigin).

## Instance methods

_This interface has no methods._

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.IntersectionObserverEntry`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.IntersectionObserverEntry`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry#browser_compatibility>_
