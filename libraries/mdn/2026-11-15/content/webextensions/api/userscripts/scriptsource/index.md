---
title: userScripts.ScriptSource
slug: Mozilla/Add-ons/WebExtensions/API/userScripts/ScriptSource
page-type: webextension-api-type
browser-compat: webextensions.api.userScripts.ScriptSource
sidebar: addonsidebar
---

The code or source file for a user script. This describes the object values of the "js" property in `execute()` and `RegisteredUserScript`.

## Type

Values of this type are an object containing these properties:

- `file` _(optional)_
  - : `string`. The path of the file containing the user script code. The path is relative to the extension's root directory.
- `code` _(optional)_
  - : `string`. JavaScript code for the user script.

`file` or `code` must be specified, not both.

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.userScripts.ScriptSource`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/userScripts/ScriptSource#browser_compatibility>_
