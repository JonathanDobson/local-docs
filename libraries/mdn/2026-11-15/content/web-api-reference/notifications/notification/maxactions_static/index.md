---
title: "Notification: maxActions static property"
short-title: maxActions
slug: Web/API/Notification/maxActions_static
page-type: web-api-static-property
browser-compat: api.Notification.maxActions_static
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The **`maxActions`** read-only static property of the `Notification` interface returns the maximum number of actions that can be displayed in a notification.

## Value

An integer.

## Description

Notification actions are buttons or controls that appear within [persistent notifications](/en-US/docs/Web/API/Notifications_API#persistent_and_non-persistent_notifications).
Actions are set using the [`actions`](/en-US/docs/Web/API/ServiceWorkerRegistration/showNotification#actions) option of the second argument of the `showNotification()` method.

Browsers typically limit the maximum number of actions they will display for a particular notification.
The `maxActions` property returns that limit, which is the maximum number of elements in the `Notification.actions` array that will be respected by the user agent.

## Examples

### Log the maximum possible number of actions

The following snippet logs the maximum number of supported actions.

```js
const maxActions = Notification.maxActions;
console.log(
  `This device can display at most ${maxActions} actions on each notification.`,
);
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Notification.maxActions_static`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Notification/maxActions_static#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Notification.maxActions_static`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Notification/maxActions_static#browser_compatibility>_

## See also

- [Using the Notifications API](/en-US/docs/Web/API/Notifications_API/Using_the_Notifications_API)
- `Notification.actions`
