---
title: "Clients: claim() method"
short-title: claim()
slug: Web/API/Clients/claim
page-type: web-api-instance-method
browser-compat: api.Clients.claim
---

> **Note:** This feature is only available in Service Workers.

The **`claim()`** method of the `Clients` interface allows an active service worker to set itself as the `controller` for all clients within its `scope`.
This triggers a `controllerchange` event on `navigator.serviceWorker` in any clients that become controlled by this service worker.

When a service worker is initially registered, pages won't use it until they next
load. The `claim()` method causes those pages to be controlled immediately.
Be aware that this results in your service worker controlling pages that loaded
regularly over the network, or possibly via a different service worker.

## Syntax

```js-nolint
claim()
```

### Parameters

None.

### Return value

A `Promise` that resolves to `undefined`.

## Examples

The following example uses `claim()` inside service worker's `activate` event listener so that clients loaded in the same scope do not need to be reloaded before their fetches will go through this service worker.

```js
self.addEventListener("activate", (event) => {
  event.waitUntil(clients.claim());
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Clients.claim`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Clients/claim#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Clients.claim`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Clients/claim#browser_compatibility>_

## See also

- [Using Service Workers](/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers)
- [The service worker lifecycle](https://web.dev/articles/service-worker-lifecycle)
- `self.skipWaiting()` - skip the service worker's waiting phase
