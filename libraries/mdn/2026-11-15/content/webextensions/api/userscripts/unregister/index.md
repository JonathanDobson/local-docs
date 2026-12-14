---
title: userScripts.unregister()
slug: Mozilla/Add-ons/WebExtensions/API/userScripts/unregister
page-type: webextension-api-function
browser-compat: webextensions.api.userScripts.unregister
sidebar: addonsidebar
---

Unregisters user scripts registered by the extension.

## Syntax

```js-nolint
let unregisteringUserScripts = browser.userScripts.unregister(
  filter       // optional object
);
```

### Parameters

- `filter` _(optional)_
  - : `userScripts.UserScriptFilter`. A list of user script IDs to unregister. If not specified, all user scripts are unregistered.

### Return value

A `Promise` fulfilled with no arguments if the user scripts are unregistered. If the request fails, the promise is rejected with an error message.

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.userScripts.unregister`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/userScripts/unregister#browser_compatibility>_
