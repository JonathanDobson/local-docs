---
title: "NotificationEvent: NotificationEvent() constructor"
short-title: NotificationEvent()
slug: Web/API/NotificationEvent/NotificationEvent
page-type: web-api-constructor
browser-compat: api.NotificationEvent.NotificationEvent
---

> **Note:** This feature is only available in Service Workers.

The **`NotificationEvent()`** constructor creates a new `NotificationEvent` object.

## Syntax

```js-nolint
new NotificationEvent(type, options)
```

### Parameters

- `type`
  - : A string with the name of the event.
    It is case-sensitive and browsers set it to `notificationclick` or `notificationclose`.
- `options`
  - : An object that, _in addition of the properties defined in `ExtendableEvent()`_, can have the following properties:
    - `notification`
      - : A `Notification` object to be used as the notification the event is dispatched on.
    - `action` _(optional)_
      - : An action associated with the notification. It defaults to `""`.

### Return value

A new `NotificationEvent()` object.

## Examples

```js
const n = new Notification("Hello");
const myNotificationEvent = new NotificationEvent(type, { notification: n });
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.NotificationEvent.NotificationEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/NotificationEvent/NotificationEvent#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.NotificationEvent.NotificationEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/NotificationEvent/NotificationEvent#browser_compatibility>_
