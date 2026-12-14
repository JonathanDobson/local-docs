---
title: userScripts.RegisteredUserScript (Legacy)
slug: Mozilla/Add-ons/WebExtensions/API/userScripts_legacy/RegisteredUserScript
page-type: webextension-api-type
browser-compat: webextensions.api.userScripts_legacy.RegisteredUserScript
sidebar: addonsidebar
---

> [!WARNING]
> This is documentation for the legacy `userScripts` API. It's available in Firefox for Manifest V2. For functionality to work with user scripts in Manifest V3 see the new `userScripts` API.

A `RegisteredUserScript` object is returned by a call to `userScripts.register()` and represents the user scripts registered in that call.

The object defines a single method, `unregister()`, which is used to unregister the user scripts.

> [!NOTE]
> If this object is destroyed (for example because it goes out of scope) then the associated scripts will be unregistered automatically, so you should keep a reference to this object for as long as you want the user scripts to stay registered.

## Methods

- `unregister()`
  - : Unregisters the user scripts represented by this object.

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.userScripts_legacy.RegisteredUserScript`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/userScripts_legacy/RegisteredUserScript#browser_compatibility>_
