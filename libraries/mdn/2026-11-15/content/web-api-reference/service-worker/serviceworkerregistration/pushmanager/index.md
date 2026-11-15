---
title: "ServiceWorkerRegistration: pushManager property"
short-title: pushManager
slug: Web/API/ServiceWorkerRegistration/pushManager
page-type: web-api-instance-property
browser-compat: api.ServiceWorkerRegistration.pushManager
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The **`pushManager`** read-only property of the
`ServiceWorkerRegistration` interface returns a reference to the
`PushManager` interface for managing push subscriptions; this includes
support for subscribing, getting an active subscription, and accessing push permission
status.

## Value

A `PushManager` object.

## Examples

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
        console.log(pushSubscription.subscriptionId);
        console.log(pushSubscription.endpoint);
        // The push subscription details needed by the application
        // server are now available, and can be sent to it using,
        // for example, the fetch() API.
      },
      (error) => {
        // During development it often helps to log errors to the
        // console. In a production environment it might make sense to
        // also report information about errors back to the
        // application server.
        console.error(error);
      },
    );
  });
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ServiceWorkerRegistration.pushManager`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/pushManager#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ServiceWorkerRegistration.pushManager`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/pushManager#browser_compatibility>_

## See also

- [Push API](/en-US/docs/Web/API/Push_API)
