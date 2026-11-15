---
title: userScripts.UserScriptFilter
slug: Mozilla/Add-ons/WebExtensions/API/userScripts/UserScriptFilter
page-type: webextension-api-type
browser-compat: webextensions.api.userScripts.UserScriptFilter
sidebar: addonsidebar
---

A list of user scripts to be processed by `userScripts.getScripts()` or `userScripts.unregister()`.

## Type

Values of this type are an object containing this property:

- `ids` _(optional)_
  - : `array` of `string`. IDs of user scripts to be processed by `userScripts.getScripts()` and `userScripts.unregister()`. This matches scripts by the `id` field of `RegisteredUserScript`. If not specified, all user scripts are matched.

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.userScripts.UserScriptFilter`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/userScripts/UserScriptFilter#browser_compatibility>_
