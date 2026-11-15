---
title: alarms.Alarm
slug: Mozilla/Add-ons/WebExtensions/API/alarms/Alarm
page-type: webextension-api-type
browser-compat: webextensions.api.alarms.Alarm
sidebar: addonsidebar
---

Information about a single alarm. This object is returned from `alarms.get()` and `alarms.getAll()`, and is passed into the `alarms.onAlarm` listener.

## Type

Values of this type are objects. They contain the following properties:

- `name`
  - : `string`. Name of this alarm. This is the name that was passed into the `alarms.create()` call that created this alarm.
- `scheduledTime`
  - : `double`. Time at which the alarm is scheduled to fire next, in [milliseconds since the epoch](https://en.wikipedia.org/wiki/Unix_time).
- `periodInMinutes` _(optional)_
  - : `double`. If this is not `null`, then the alarm is periodic, and this represents its period in minutes.

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.alarms.Alarm`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/alarms/Alarm#browser_compatibility>_

> [!NOTE]
> This API is based on Chromium's [`chrome.alarms`](https://developer.chrome.com/docs/extensions/reference/api/alarms) API.
