---
title: alarms
slug: Mozilla/Add-ons/WebExtensions/API/alarms
page-type: webextension-api
browser-compat: webextensions.api.alarms
sidebar: addonsidebar
---

Schedule code to run at a specific time in the future. This is like `Window.setTimeout()` and `Window.setInterval()`, except that those functions don't work with background pages that are loaded on demand.

Alarms do not persist across browser sessions. They are created globally across all contexts of a single extension. E.g. alarm created in background script will fire [`onAlarm`](/en-US/docs/Mozilla/Add-ons/WebExtensions/API/alarms/onAlarm) event in background script, options page, popup page and extension tabs (and vice versa). Alarms API is not available in [Content scripts](/en-US/docs/Mozilla/Add-ons/WebExtensions/Content_scripts#webextension_apis).

To use this API you need to have the "alarms" [permission](/en-US/docs/Mozilla/Add-ons/WebExtensions/manifest.json/permissions).

## Types

- `alarms.Alarm`
  - : Information about a particular alarm.

## Methods

- `alarms.clear()`
  - : Clear a specific alarm, given its name.
- `alarms.clearAll()`
  - : Clear all scheduled alarms.
- `alarms.create()`
  - : Create a new alarm.
- `alarms.get()`
  - : Retrieves a specific alarm, given its name.
- `alarms.getAll()`
  - : Retrieve all scheduled alarms.

## Events

- `alarms.onAlarm`
  - : Fired when an alarm goes off.

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.alarms`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/alarms#browser_compatibility>_

> [!NOTE]
> This API is based on Chromium's [`chrome.alarms`](https://developer.chrome.com/docs/extensions/reference/api/alarms) API.
