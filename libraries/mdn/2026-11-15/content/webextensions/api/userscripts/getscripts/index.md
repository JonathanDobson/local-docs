---
title: userScripts.getScripts()
slug: Mozilla/Add-ons/WebExtensions/API/userScripts/getScripts
page-type: webextension-api-function
browser-compat: webextensions.api.userScripts.getScripts
sidebar: addonsidebar
---

Returns user scripts registered by the extension.

## Syntax

```js-nolint
const gettingUserScripts = await browser.userScripts.getScripts(
  filter       // object
);
```

### Parameters

- `filter` _(optional)_
  - : `userScripts.UserScriptFilter`. A list of user script IDs to return.

### Return value

A `Promise` fulfilled with an array of `userScripts.RegisteredUserScript` objects. If no matching user scripts are found, the array is empty. If the request fails, the promise is rejected with an error message.

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.userScripts.getScripts`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/userScripts/getScripts#browser_compatibility>_
