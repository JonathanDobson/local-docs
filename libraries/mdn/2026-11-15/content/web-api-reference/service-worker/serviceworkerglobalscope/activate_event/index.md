---
title: "ServiceWorkerGlobalScope: activate event"
short-title: activate
slug: Web/API/ServiceWorkerGlobalScope/activate_event
page-type: web-api-event
browser-compat: api.ServiceWorkerGlobalScope.activate_event
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is only available in Service Workers.

The **`activate`** event of the `ServiceWorkerGlobalScope` interface is fired when a `ServiceWorkerRegistration` acquires a new `ServiceWorkerRegistration.active` worker.

This event is not cancelable and does not bubble.

## Syntax

Use the event name in `addEventListener()`:

```js-nolint
addEventListener("activate", (event) => { })
```

Alternatively, assign to the [event handler property](/en-US/docs/Web/API/Document_Object_Model/Events#using_onevent_properties) of the interface:

```js-nolint
onactivate = (event) => { }
```

## Event type

An `ExtendableEvent`. Inherits from `Event`.

## Examples

The following snippet shows how you could use an `activate` event handler to upgrade a cache.

```js
self.addEventListener("activate", (event) => {
  const cacheAllowlist = ["v2"];

  event.waitUntil(
    caches.keys().then((cacheNames) =>
      Promise.all(
        cacheNames.map((cacheName) => {
          if (!cacheAllowlist.includes(cacheName)) {
            return caches.delete(cacheName);
          }
          return undefined;
        }),
      ),
    ),
  );
});
```

You can also set up the event handler using the `onactivate` property (but note that this replaces other event listeners added using `onactivate`, if any):

```js
self.onactivate = (event) => {
  // …
};
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ServiceWorkerGlobalScope.activate_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/activate_event#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ServiceWorkerGlobalScope.activate_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/activate_event#browser_compatibility>_

## See also

- `install` event
- `ServiceWorkerGlobalScope`
- [Service Worker API](/en-US/docs/Web/API/Service_Worker_API)
