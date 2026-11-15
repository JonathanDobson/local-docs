---
title: PushManager
slug: Web/API/PushManager
page-type: web-api-interface
browser-compat: api.PushManager
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The **`PushManager`** interface of the [Push API](/en-US/docs/Web/API/Push_API) provides a way to receive notifications from third-party servers as well as request URLs for push notifications.

This interface is accessed via the `ServiceWorkerRegistration.pushManager` property.

## Static properties

- [`PushManager.supportedContentEncodings`](/en-US/docs/Web/API/PushManager/supportedContentEncodings_static) _(read-only)_
  - : Returns an array of supported content codings that can be used to encrypt the payload of a push message.

## Instance methods

- `PushManager.getSubscription()`
  - : Retrieves an existing push subscription. It returns a `Promise` that resolves to a `PushSubscription` object containing details of an existing subscription. If no existing subscription exists, this resolves to a `null` value.
- `PushManager.permissionState()`
  - : Returns a `Promise` that resolves to the permission state of the current `PushManager`, which will be one of `'granted'`, `'denied'`, or `'prompt'`.
- `PushManager.subscribe()`
  - : Subscribes to a push service. It returns a `Promise` that resolves to a `PushSubscription` object containing details of a push subscription. A new push subscription is created if the current service worker does not have an existing subscription.

### Deprecated methods

- `PushManager.hasPermission()` _(deprecated)_ _(non-standard)_
  - : Returns a `Promise` that resolves to the `PushPermissionStatus` of the requesting webapp, which will be one of `granted`, `denied`, or `default`. Replaced by `PushManager.permissionState()`.
- `PushManager.register()` _(deprecated)_ _(non-standard)_
  - : Subscribes to a push subscription. Replaced by `PushManager.subscribe()`.
- `PushManager.registrations()` _(deprecated)_ _(non-standard)_
  - : Retrieves existing push subscriptions. Replaced by `PushManager.getSubscription()`.
- `PushManager.unregister()` _(deprecated)_ _(non-standard)_
  - : Unregisters and deletes a specified subscription endpoint. In the updated API, a subscription is unregistered by calling the `PushSubscription.unsubscribe()` method.

## Example

```js
this.onpush = (event) => {
  console.log(event.data);
  // From here we can write the data to IndexedDB, send it to any open
  // windows, display a notification, etc.
};

navigator.serviceWorker
  .register("serviceworker.js")
  .then((serviceWorkerRegistration) => {
    serviceWorkerRegistration.pushManager.subscribe().then(
      (pushSubscription) => {
        console.log(pushSubscription.endpoint);
        // The push subscription details needed by the application
        // server are now available, and can be sent to it using,
        // for example, the fetch() API.
      },
      (error) => {
        console.error(error);
      },
    );
  });
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.PushManager`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PushManager#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.PushManager`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PushManager#browser_compatibility>_

## See also

- [Push API](/en-US/docs/Web/API/Push_API)
- [Service Worker API](/en-US/docs/Web/API/Service_Worker_API)
