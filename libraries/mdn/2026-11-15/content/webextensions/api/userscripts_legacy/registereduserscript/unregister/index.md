---
title: RegisteredUserScript.unregister() (Legacy)
slug: Mozilla/Add-ons/WebExtensions/API/userScripts_legacy/RegisteredUserScript/unregister
page-type: webextension-api-function
browser-compat: webextensions.api.userScripts_legacy.RegisteredUserScript.unregister
sidebar: addonsidebar
---

> [!WARNING]
> This is documentation for the legacy `userScripts` API. It's available in Firefox for Manifest V2. For functionality to work with user scripts in Manifest V3 see the new `userScripts` API.

The `unregister()` method of the `RegisteredUserScript` object unregisters the user scripts represented by the object, user scripts that were registered using `userScripts.register()`.

> [!NOTE]
> User Scripts are automatically unregistered when the related extension page (from which the user scripts were registered) is unloaded, so you should register a user script from an extension page that persists at least as long as you want the user scripts to stay registered.

## Syntax

```js-nolint
const registeredUserScript = await browser.userScripts.register(
  userScriptOptions       // object
);
// …
await registeredUserScript.unregister()
```

### Parameters

None.

### Return value

A `Promise` that is resolved once the user scripts are unregistered. The promise does not return a value.

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.userScripts_legacy.RegisteredUserScript.unregister`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/userScripts_legacy/RegisteredUserScript/unregister#browser_compatibility>_

## See also

- `userScripts.register()`
- `RegisteredUserScript`
