---
title: "IntersectionObserver: delay property"
short-title: delay
slug: Web/API/IntersectionObserver/delay
page-type: web-api-instance-property
status:
  - experimental
browser-compat: api.IntersectionObserver.delay
---

> **Experimental:** this is an experimental technology. Check browser compatibility before using it in production.

The **`delay`** read-only property of the `IntersectionObserver` interface indicates the minimum delay between notifications from this observer.

The delay is used to limit the rate at which notifications should be provided when [tracking visibility](/en-US/docs/Web/API/IntersectionObserver/trackVisibility), as this is a computationally intensive operation.
The recommendation when tracking visibility is that you set the delay to the largest tolerable value.

## Value

A positive number in milliseconds.

The value is set using the [`option.delay`](/en-US/docs/Web/API/IntersectionObserver/IntersectionObserver#delay) argument to the `IntersectionObserver()` constructor.
The value is clamped to 100 or greater if `trackVisibility` is `true`, but otherwise defaults to 0.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.IntersectionObserver.delay`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/delay#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.IntersectionObserver.delay`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/delay#browser_compatibility>_

## See also

- [Timing element visibility with the Intersection Observer API](/en-US/docs/Web/API/Intersection_Observer_API/Timing_element_visibility)
