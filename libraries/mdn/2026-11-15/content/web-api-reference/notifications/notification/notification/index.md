---
title: "Notification: Notification() constructor"
short-title: Notification()
slug: Web/API/Notification/Notification
page-type: web-api-constructor
browser-compat: api.Notification.Notification
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The **`Notification()`** constructor creates a new `Notification` object instance, which represents a user notification.

> [!WARNING]
> This constructor throws a `TypeError` when called in nearly all mobile browsers.
> Instead, you need to register a service worker and use `ServiceWorkerRegistration.showNotification()`.

## Syntax

```js-nolint
new Notification(title)
new Notification(title, options)
```

### Parameters

- `title`
  - : Defines a title for the notification, which is shown at the top of the notification window.
- `options` _(optional)_
  - : An options object containing any custom settings that you want to apply to the notification.
    The possible options are:
    - `actions` _(optional)_
      - : Must be unspecified or an empty array.
        `actions` is only supported for [persistent notifications](/en-US/docs/Web/API/Notifications_API#persistent_and_non-persistent_notifications) fired from a service worker using `ServiceWorkerRegistration.showNotification()`.
    - `badge` _(optional)_
      - : A string containing the URL of a small icon representing the web application itself.
        The badge is used by the platform when there is not enough space to display the full notification — for example, in a status bar.
        It should have less visual priority than the `icon` and `image` options.
        On Android, the badge should accommodate up to 4x display resolution (about 96×96px), and the image will be automatically masked to a monochrome silhouette.
    - `body` _(optional)_
      - : A string representing the body text of the notification, which is displayed below the title.
        The default is the empty string.
    - `data` _(optional)_
      - : Arbitrary data that you want associated with the notification.
        This can be of any [structured-clonable](/en-US/docs/Web/API/Web_Workers_API/Structured_clone_algorithm#supported_types) data type.
        The default is `null`.
    - `dir` _(optional)_
      - : The direction in which to display the notification.
        It defaults to `auto`, which just adopts the browser's language setting behavior, but you can override that behavior by setting values of `ltr` and `rtl` (although most browsers seem to ignore these settings.)
    - `icon` _(optional)_
      - : A string containing the URL of a small image that reinforces the notification — for example, an app logo or a photo of the message sender.
        It is displayed alongside the notification title and body.
    - `image` _(optional)_
      - : A string containing the URL of a large image displayed as part of the notification's content body — for example, a news photo or product thumbnail.
        It has the highest visual priority of the three image options (`image`, `icon`, `badge`). See [Notifications with different images](/en-US/docs/Web/API/ServiceWorkerRegistration/showNotification#notifications_with_different_images) for a comparison of these three image options.
    - `lang` _(optional)_
      - : The notification's language, as specified using a string representing a BCP 47 language tag.
        The default is the empty string.
    - `navigate` _(optional)_ _(experimental)_
      - : A string containing a URL to navigate to when the user activates the notification.
        When set, the user agent navigates to this URL instead of firing the `click` event.
        The value is parsed relative to the base URL of the page.
        See `Notification.navigate` for more information.
    - `renotify` _(optional)_
      - : A boolean value specifying whether the user should be notified after a new notification replaces an old one.
        The default is `false`, which means they won't be notified.
        If `true`, `tag` must also be set.
    - `requireInteraction` _(optional)_
      - : Indicates that a notification should remain active until the user clicks or dismisses it, rather than closing automatically.
        The default value is `false`.
    - `silent` _(optional)_
      - : A boolean value specifying whether the notification should be silent, i.e., no sounds or vibrations should be issued regardless of the device settings.
        If set to `true`, the notification is silent; if set to `null` (the default value), the device's default settings are respected.
    - `tag` _(optional)_
      - : A string representing an identifying tag for the notification.
        The default is the empty string.
    - `timestamp` _(optional)_
      - : A timestamp, given as Unix time in milliseconds, representing the time associated with the notification.
        This could be in the past when a notification is used for a message that couldn't immediately be delivered because the device was offline, or in the future for a meeting that is about to start.
    - `vibrate` _(optional)_
      - : A [vibration pattern](/en-US/docs/Web/API/Vibration_API#vibration_patterns) for the device's vibration hardware to emit with the notification.
        If specified, `silent` must not be `true`.

### Return value

An instance of the `Notification` object.

### Exceptions

- `TypeError`
  - : Thrown if:
    - The constructor is called within the `ServiceWorkerGlobalScope`.
    - The `actions` option is specified and is not empty.
    - The `silent` option is `true` and the `vibrate` option is specified.
    - The `renotify` option is `true` but the `tag` option is empty.
- `DataCloneError` `DOMException`
  - : Thrown if serializing the `data` option failed for some reason.

## Description

The constructor creates a new `Notification` object instance, which represents a user notification.

You must get permission to display notifications using `Notification.requestPermission()`.
The permission may not be grantable, for example if the page is in private browsing mode.

This constructor throws a `TypeError` when called in nearly all mobile browsers, and this is unlikely to change, because web pages on mobile devices almost never "run in the background", which is the main use case for notifications.
Instead, you need to register a service worker and use `ServiceWorkerRegistration.showNotification()`.
See [Chrome issue #481856](https://crbug.com/481856) for more information.

## Examples

For more examples, see the `Notification` page and [Using the Notifications API](/en-US/docs/Web/API/Notifications_API/Using_the_Notifications_API).

### Basic example

This is a basic example that shows a notification if permission is already granted.
This will not work on mobile devices.

```js
if (Notification.permission === "granted") {
  const notification = new Notification("Hi there!");
}
```

### Using Notification() as a fallback

This example shows a more robust approach that allows showing notifications on both desktop and mobile devices.

First we check if `Notification` is supported, and if permission has been granted, returning early if either condition is not met.
We then check if there is an active service worker.
If so, we use it to call `ServiceWorkerRegistration.showNotification()`; if not, we fall back to calling the constructor.

```js
async function showNotification(title, options = {}) {
  if (!("Notification" in window)) return;
  if (Notification.permission !== "granted") return;

  // Only use SW if one is already active — don't hang waiting
  const swReg = navigator.serviceWorker?.controller
    ? await navigator.serviceWorker.getRegistration()
    : null;

  if (swReg) {
    await swReg.showNotification(title, options);
  } else {
    new Notification(title, options);
  }
}
```

Note that this will still throw an error on a mobile device if the page does not have a service worker ready.
Depending on your application, you might wrap this code in a `try...catch` block.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Notification.Notification`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Notification/Notification#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Notification.Notification`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Notification/Notification#browser_compatibility>_

## See also

- [Using the Notifications API](/en-US/docs/Web/API/Notifications_API/Using_the_Notifications_API)
