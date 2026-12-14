---
title: "ServiceWorkerGlobalScope: sync event"
short-title: sync
slug: Web/API/ServiceWorkerGlobalScope/sync_event
page-type: web-api-event
browser-compat: api.ServiceWorkerGlobalScope.sync_event
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is only available in Service Workers.

The **`sync`** event of the `ServiceWorkerGlobalScope` interface is fired when the page (or worker) that registered the event with the `SyncManager` is running and as soon as network connectivity is available.

This event is not cancelable and does not bubble.

## Syntax

Use the event name in `addEventListener()`:

```js-nolint
addEventListener("sync", (event) => { })
```

Alternatively, assign to the [event handler property](/en-US/docs/Web/API/Document_Object_Model/Events#using_onevent_properties) of the interface:

```js-nolint
onsync = (event) => { }
```

## Event type

A `SyncEvent`. Inherits from `ExtendableEvent` and `Event`.

## Examples

The following example shows how to respond to a sync event in the service worker.

```js
self.addEventListener("sync", (event) => {
  if (event.tag === "sync-messages") {
    event.waitUntil(sendOutboxMessages());
  }
});
```

You can also set up the event handler using the `onsync` property (but note that this replaces other event listeners added using `onsync`, if any):

```js
self.onsync = (event) => {
  // …
};
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ServiceWorkerGlobalScope.sync_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/sync_event#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ServiceWorkerGlobalScope.sync_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/sync_event#browser_compatibility>_

## See also

- [Richer offline experiences with the Periodic Background Sync API](https://developer.chrome.com/docs/capabilities/periodic-background-sync)
