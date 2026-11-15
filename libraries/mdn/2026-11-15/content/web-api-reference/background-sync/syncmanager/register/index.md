---
title: "SyncManager: register() method"
short-title: register()
slug: Web/API/SyncManager/register
page-type: web-api-instance-method
browser-compat: api.SyncManager.register
---

> **Note:** This feature is available in Web Workers.

The **`register()`** method of the `SyncManager` interface registers a synchronization event, triggering a `sync` event inside the associated service worker as soon as network connectivity is available.

## Syntax

```js-nolint
register(tag)
```

### Parameters

- `tag`
  - : An identifier for this synchronization event. This will be the value of the `tag` property of the `SyncEvent` that gets passed into the service worker's `sync` event handler.

### Return value

A `Promise` that resolves to `undefined`.

### Exceptions

- `InvalidStateError` `DOMException`
  - : Thrown if current service worker is not active.
- `NotAllowedError` `DOMException`
  - : Thrown if background sync has been disabled by the user.

## Examples

The following asynchronous function registers a background sync from a browsing context:

```js
async function syncMessagesLater() {
  const registration = await navigator.serviceWorker.ready;
  try {
    await registration.sync.register("sync-messages");
  } catch {
    console.log("Background Sync could not be registered!");
  }
}
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.SyncManager.register`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/SyncManager/register#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.SyncManager.register`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/SyncManager/register#browser_compatibility>_
