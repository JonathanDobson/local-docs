---
title: "IntersectionObserver: unobserve() method"
short-title: unobserve()
slug: Web/API/IntersectionObserver/unobserve
page-type: web-api-instance-method
browser-compat: api.IntersectionObserver.unobserve
---

The **`unobserve()`** method of the `IntersectionObserver` interface instructs the `IntersectionObserver` to stop observing the specified target element.

## Syntax

```js-nolint
unobserve(target)
```

### Parameters

- `target`
  - : The `Element` to cease observing.
    If the specified element isn't being observed, this method does nothing and no exception is thrown.

### Return value

None (`undefined`).

## Examples

This snippet shows an observer being created, an element being observed, and then being
unobserved.

```js
const observer = new IntersectionObserver(callback);
observer.observe(document.getElementById("elementToObserve"));

// …

observer.unobserve(document.getElementById("elementToObserve"));
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.IntersectionObserver.unobserve`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/unobserve#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.IntersectionObserver.unobserve`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/unobserve#browser_compatibility>_

## See also

- [Intersection Observer API](/en-US/docs/Web/API/Intersection_Observer_API)
- `IntersectionObserver.observe()`
