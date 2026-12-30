---
title: "IntersectionObserver: takeRecords() method"
short-title: takeRecords()
slug: Web/API/IntersectionObserver/takeRecords
page-type: web-api-instance-method
browser-compat: api.IntersectionObserver.takeRecords
---

The **`takeRecords()`** method of the `IntersectionObserver` interface returns an array of `IntersectionObserverEntry` objects, one for each targeted element which has experienced an intersection change since the last time the intersections were checked, either explicitly through a call to this method or implicitly by an automatic call to the observer's callback.

> [!NOTE]
> If you use the callback to monitor these changes, you don't need to call this method.
> Calling this method clears the pending intersection list, so the callback will not be run.

## Syntax

```js-nolint
takeRecords()
```

### Parameters

None.

### Return value

An array of `IntersectionObserverEntry` objects, one for each target element whose intersection with the root has changed since the last time the intersections were checked.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.IntersectionObserver.takeRecords`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/takeRecords#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.IntersectionObserver.takeRecords`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/takeRecords#browser_compatibility>_

## See also

- [Intersection Observer API](/en-US/docs/Web/API/Intersection_Observer_API)
