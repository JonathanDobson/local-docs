---
title: "Notification: renotify property"
short-title: renotify
slug: Web/API/Notification/renotify
page-type: web-api-instance-property
status:
  - experimental
browser-compat: api.Notification.renotify
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Experimental:** this is an experimental technology. Check browser compatibility before using it in production.

> **Note:** This feature is available in Web Workers.

The **`renotify`** read-only property of the
`Notification` interface specifies whether the user should be notified
after a new notification replaces an old one, as specified in the `renotify`
option of the `Notification()` constructor.

## Value

A boolean value. `false` is the default; `true` makes
the notification renotify the user.

## Examples

The following snippet is intended to fire a notification that renotifies the user after
it has been replaced; a simple `options` object is created, and then the
notification is fired using the `Notification()` constructor.

```js
const options = {
  body: "Your code submission has received 3 new review comments.",
  renotify: true,
};

const n = new Notification("New review activity", options);

console.log(n.renotify); // true
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Notification.renotify`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Notification/renotify#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Notification.renotify`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Notification/renotify#browser_compatibility>_

## See also

- [Using the Notifications API](/en-US/docs/Web/API/Notifications_API/Using_the_Notifications_API)
