---
title: "FetchEvent: isReload property"
short-title: isReload
slug: Web/API/FetchEvent/isReload
page-type: web-api-instance-property
status:
  - deprecated
  - non-standard
browser-compat: api.FetchEvent.isReload
---

> **Non-standard:** this feature is not on a standards track.

> **Note:** This feature is only available in Service Workers.

The **`isReload`** read-only property of the
`FetchEvent` interface returns `true` if the event was
dispatched by the user attempting to reload the page, and `false` otherwise.
Pressing the refresh button is a reload while clicking a link and pressing the back
button is not.

## Value

A boolean value.

## Examples

```js
self.addEventListener("fetch", (event) => {
  event.respondWith(async () => {
    if (event.isReload) {
      // Return something
    } else {
      // Return something else
    }
  })();
});
```

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.FetchEvent.isReload`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/FetchEvent/isReload#browser_compatibility>_

## See also

- [Using Service Workers](/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers)
- [Service workers basic code example](https://github.com/mdn/dom-examples/tree/main/service-worker/simple-service-worker)
- [Using web workers](/en-US/docs/Web/API/Web_Workers_API/Using_web_workers)
