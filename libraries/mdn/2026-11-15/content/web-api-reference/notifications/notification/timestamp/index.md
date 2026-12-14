---
title: "Notification: timestamp property"
short-title: timestamp
slug: Web/API/Notification/timestamp
page-type: web-api-instance-property
status:
  - experimental
browser-compat: api.Notification.timestamp
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Experimental:** this is an experimental technology. Check browser compatibility before using it in production.

> **Note:** This feature is available in Web Workers.

The **`timestamp`** read-only property of the
`Notification` interface returns a number, as
specified in the `timestamp` option of the
`Notification()` constructor.

The notification's timestamp can represent the time, in milliseconds since 00:00:00 UTC
on 1 January 1970, of the event for which the notification was created, or it can be an
arbitrary timestamp that you want associated with the notification. For example, a
timestamp for an upcoming meeting could be set in the future, whereas a timestamp for a
missed message could be set in the past.

## Value

A number representing a timestamp, given as Unix time in milliseconds.

## Examples

The following snippet fires a notification; a simple `options` object is
created, then the notification is fired using the `Notification()`
constructor.

```js
const dts = Math.floor(Date.now());

const options = {
  body: "Your code submission has received 3 new review comments.",
  timestamp: dts,
};

const n = new Notification("New review activity", options);

console.log(n.timestamp); // Logs the timestamp
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Notification.timestamp`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Notification/timestamp#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Notification.timestamp`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Notification/timestamp#browser_compatibility>_

## See also

- [Using the Notifications API](/en-US/docs/Web/API/Notifications_API/Using_the_Notifications_API)
