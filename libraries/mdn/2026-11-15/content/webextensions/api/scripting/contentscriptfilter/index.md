---
title: scripting.ContentScriptFilter
slug: Mozilla/Add-ons/WebExtensions/API/scripting/ContentScriptFilter
page-type: webextension-api-type
browser-compat: webextensions.api.scripting.ContentScriptFilter
sidebar: addonsidebar
---

This object contains a list of IDs of scripts to retrieve with `scripting.getRegisteredContentScripts()` or to unregister with `scripting.unregisterContentScripts()`.

## Type

Values of this type are objects. They contain these properties:

- `ids`
  - : `array` of `string`. Array of scripts IDs.

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.scripting.ContentScriptFilter`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/scripting/ContentScriptFilter#browser_compatibility>_

> [!NOTE]
> This API is based on Chromium's [`chrome.scripting`](https://developer.chrome.com/docs/extensions/reference/api/scripting#type-ContentScriptFilter) API.
