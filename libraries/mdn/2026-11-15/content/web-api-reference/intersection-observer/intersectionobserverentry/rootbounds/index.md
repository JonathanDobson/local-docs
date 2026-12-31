---
title: "IntersectionObserverEntry: rootBounds property"
short-title: rootBounds
slug: Web/API/IntersectionObserverEntry/rootBounds
page-type: web-api-instance-property
browser-compat: api.IntersectionObserverEntry.rootBounds
---

The **`rootBounds`** read-only property of the `IntersectionObserverEntry` interface is a `DOMRectReadOnly` corresponding to the `target`'s root intersection rectangle, offset by the `IntersectionObserver.rootMargin` if one is specified.

## Value

A `DOMRectReadOnly` which describes the root intersection rectangle.
For roots which are the `Document`'s viewport, this rectangle is the bounds rectangle of the entire document.
Otherwise, it's the bounds of the root element.

This rectangle is offset by the values in `IntersectionObserver.rootMargin`.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.IntersectionObserverEntry.rootBounds`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/rootBounds#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.IntersectionObserverEntry.rootBounds`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/rootBounds#browser_compatibility>_
