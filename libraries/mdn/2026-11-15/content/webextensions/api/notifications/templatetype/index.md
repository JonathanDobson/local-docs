---
title: notifications.TemplateType
slug: Mozilla/Add-ons/WebExtensions/API/notifications/TemplateType
page-type: webextension-api-type
browser-compat: webextensions.api.notifications.TemplateType
sidebar: addonsidebar
---

This is a string, and represents the type of notification to create. There are four types of notification: "basic", "image", "list", "progress".

This is passed into `notifications.create()` and `notifications.update()` as the `type` property of `NotificationOptions`.

## Type

Values of this type are strings. Possible values are:

- `"basic"`: the notification includes:
  - a title (`NotificationOptions.title`)
  - a message (`NotificationOptions.message`)
  - an icon (`NotificationOptions.iconUrl`) _(optional)_
  - an extra message (`NotificationOptions.contextMessage`) _(optional)_
  - up to two buttons (`NotificationOptions.buttons`) _(optional)_

- `"image"`: everything in `"basic"` and also:
  - an image (`NotificationOptions.imageUrl`)

- `"list"`: everything in `"basic"` and also:
  - a list of items (`NotificationOptions.items`)

- `"progress"`: everything in `"basic"` and also:
  - a progress indicator (`NotificationOptions.progress`)

Currently Firefox only supports "basic" here.

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.notifications.TemplateType`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/notifications/TemplateType#browser_compatibility>_

> [!NOTE]
> This API is based on Chromium's [`chrome.notifications`](https://developer.chrome.com/docs/extensions/reference/api/notifications) API.
