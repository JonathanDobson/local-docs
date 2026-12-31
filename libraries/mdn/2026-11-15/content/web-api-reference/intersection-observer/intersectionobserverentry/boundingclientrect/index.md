---
title: "IntersectionObserverEntry: boundingClientRect property"
short-title: boundingClientRect
slug: Web/API/IntersectionObserverEntry/boundingClientRect
page-type: web-api-instance-property
browser-compat: api.IntersectionObserverEntry.boundingClientRect
---

The **`boundingClientRect`** read-only property of the `IntersectionObserverEntry` interface returns a `DOMRectReadOnly` which in essence describes a rectangle describing the smallest rectangle that contains the entire target element.

## Value

A `DOMRectReadOnly` which describes the smallest rectangle that contains every part of the target element whose intersection change is being described.
This value is obtained using the same algorithm as `Element.getBoundingClientRect()`, so refer to that article for details on precisely what is done to obtain this rectangle and what is and is not included within its bounds.

In the general case, however, it's safe to think of this as the bounds rectangle of the target element.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.IntersectionObserverEntry.boundingClientRect`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/boundingClientRect#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.IntersectionObserverEntry.boundingClientRect`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/boundingClientRect#browser_compatibility>_
