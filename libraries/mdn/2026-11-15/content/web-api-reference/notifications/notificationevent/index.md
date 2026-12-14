---
title: NotificationEvent
slug: Web/API/NotificationEvent
page-type: web-api-interface
browser-compat: api.NotificationEvent
---

> **Note:** This feature is only available in Service Workers.

The **`NotificationEvent`** interface of the Notifications API represents a notification event dispatched on the `ServiceWorkerGlobalScope` of a `ServiceWorker`.

This interface inherits from the `ExtendableEvent` interface.

> [!NOTE]
> Only persistent notification events, fired at the `ServiceWorkerGlobalScope` object, implement the `NotificationEvent` interface. Non-persistent notification events, fired at the `Notification` object, implement the `Event` interface.

## Constructor

- `NotificationEvent()`
  - : Creates a new `NotificationEvent` object.

## Instance properties

_Also inherits properties from its parent interface, `ExtendableEvent`_.

- `NotificationEvent.notification` _(read-only)_
  - : Returns a `Notification` object representing the notification that was clicked to fire the event.
- `NotificationEvent.action` _(read-only)_
  - : Returns the string ID of the notification button the user clicked. This value returns an empty string if the user clicked the notification somewhere other than an action button, or the notification does not have a button.

## Instance methods

_Also inherits methods from its parent interface, `ExtendableEvent`_.

## Example

```js
self.addEventListener("notificationclick", (event) => {
  console.log(`On notification click: ${event.notification.tag}`);
  event.notification.close();

  // This looks to see if the current is already open and
  // focuses if it is
  event.waitUntil(
    clients
      .matchAll({
        type: "window",
      })
      .then((clientList) => {
        for (const client of clientList) {
          if (client.url === "/" && "focus" in client) return client.focus();
        }
        if (clients.openWindow) return clients.openWindow("/");
      }),
  );
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.NotificationEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/NotificationEvent#specifications>_

> [!NOTE]
> This interface is specified in the [Notifications API](/en-US/docs/Web/API/Notifications_API), but accessed through `ServiceWorkerGlobalScope`.

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.NotificationEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/NotificationEvent#browser_compatibility>_
