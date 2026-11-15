---
title: Notification
slug: Web/API/Notification
page-type: web-api-interface
browser-compat: api.Notification
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The **`Notification`** interface of the Notifications API is used to configure and display desktop notifications to the user.

These notifications' appearance and specific functionality vary across platforms but generally they provide a way to asynchronously provide information to the user.

## Constructor

- `Notification()`
  - : Creates a new instance of the `Notification` object.

## Static properties

_Also inherits properties from its parent interface, `EventTarget`_.

- `Notification.permission` _(read-only)_
  - : A string representing the current permission to display notifications. Possible values are:
    - `denied` — The user refuses to have notifications displayed.
    - `granted` — The user accepts having notifications displayed.
    - `default` — The user choice is unknown and therefore the browser will act as if the value were denied.

- `Notification.maxActions` _(read-only)_
  - : The maximum number of actions supported by the device and the User Agent.

## Instance properties

_Also inherits properties from its parent interface, `EventTarget`_.

- `Notification.actions` _(read-only)_
  - : The actions array of the notification as specified in the constructor's `options` parameter.
- `Notification.badge` _(read-only)_
  - : A string containing the URL of an image to represent the notification when there is not enough space to display the notification itself such as for example, the Android Notification Bar. On Android devices, the badge should accommodate devices up to 4x resolution, about 96 by 96 px, and the image will be automatically masked.
- `Notification.body` _(read-only)_
  - : The body string of the notification as specified in the constructor's `options` parameter.
- `Notification.data` _(read-only)_
  - : Returns a structured clone of the notification's data.
- `Notification.dir` _(read-only)_
  - : The text direction of the notification as specified in the constructor's `options` parameter.
- `Notification.icon` _(read-only)_
  - : The URL of the image used as an icon of the notification as specified in the constructor's `options` parameter.
- `Notification.image` _(read-only)_ _(experimental)_
  - : The URL of an image to be displayed as part of the notification, as specified in the constructor's `options` parameter.
- `Notification.lang` _(read-only)_
  - : The language code of the notification as specified in the constructor's `options` parameter.
- `Notification.navigate` _(read-only)_
  - : The navigation URL of the notification. When set, activating the notification navigates to this URL instead of firing the `click` or `notificationclick` event.
- `Notification.renotify` _(read-only)_ _(experimental)_
  - : Specifies whether the user should be notified after a new notification replaces an old one.
- `Notification.requireInteraction` _(read-only)_
  - : A boolean value indicating that a notification should remain active until the user clicks or dismisses it, rather than closing automatically.
- `Notification.silent` _(read-only)_
  - : Specifies whether the notification should be silent — i.e., no sounds or vibrations should be issued regardless of the device settings.
- `Notification.tag` _(read-only)_
  - : The ID of the notification (if any) as specified in the constructor's `options` parameter.
- `Notification.timestamp` _(read-only)_ _(experimental)_
  - : Specifies the time at which a notification is created or applicable (past, present, or future).
- `Notification.title` _(read-only)_
  - : The title of the notification as specified in the first parameter of the constructor.
- `Notification.vibrate` _(read-only)_ _(deprecated)_ _(non-standard)_
  - : Specifies a vibration pattern for devices with vibration hardware to emit.

## Static methods

_Also inherits methods from its parent interface, `EventTarget`_.

- `Notification.requestPermission()`
  - : Requests permission from the user to display notifications.

## Instance methods

_Also inherits methods from its parent interface, `EventTarget`_.

- `Notification.close()`
  - : Programmatically closes a notification instance.

## Events

_Also inherits events from its parent interface, `EventTarget`_.

- `click`
  - : Fires when the user clicks the notification.
- `close`
  - : Fires when the user closes the notification.
- `error`
  - : Fires when the notification encounters an error.
- `show`
  - : Fires when the notification is displayed.

## Examples

Assume this basic HTML:

```html
<button>Notify me!</button>
```

It's possible to send a notification as follows — here we present a fairly verbose and complete set of code you could use if you wanted to first check whether notifications are supported, then check if permission has been granted for the current origin to send notifications, then request permission if required, before then sending a notification.

```js
document.querySelector("button").addEventListener("click", notifyMe);

function notifyMe() {
  if (!("Notification" in window)) {
    // Check if the browser supports notifications
    alert("This browser does not support desktop notification");
  } else if (Notification.permission === "granted") {
    // Check whether notification permissions have already been granted;
    // if so, create a notification
    const notification = new Notification("Hi there!");
    // …
  } else if (Notification.permission !== "denied") {
    // We need to ask the user for permission
    Notification.requestPermission().then((permission) => {
      // If the user accepts, let's create a notification
      if (permission === "granted") {
        const notification = new Notification("Hi there!");
        // …
      }
    });
  }

  // At last, if the user has denied notifications, and you
  // want to be respectful there is no need to bother them anymore.
}
```

We no longer show a live sample on this page, as Chrome and Firefox no longer allow notification permissions to be requested from cross-origin `<iframe>`s, with other browsers to follow. To see an example in action, check out our [To-do list example](https://github.com/mdn/dom-examples/tree/main/to-do-notifications) (also see [the app running live](https://mdn.github.io/dom-examples/to-do-notifications/)).

> [!NOTE]
> In the above example we spawn notifications in response to a user gesture (clicking a button). This is not only best practice — you should not be spamming users with notifications they didn't agree to — but going forward browsers will explicitly disallow notifications not triggered in response to a user gesture. Firefox is already doing this from version 72, for example.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Notification`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Notification#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Notification`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Notification#browser_compatibility>_

## See also

- [Using the Notifications API](/en-US/docs/Web/API/Notifications_API/Using_the_Notifications_API)
