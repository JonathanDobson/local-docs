---
title: userScripts.getWorldConfigurations()
slug: Mozilla/Add-ons/WebExtensions/API/userScripts/getWorldConfigurations
page-type: webextension-api-function
browser-compat: webextensions.api.userScripts.getWorldConfigurations
sidebar: addonsidebar
---

Returns all the `USER_SCRIPT` world configurations registered by the extension with `userScripts.configureWorld()`.

## Syntax

```js-nolint
const gettingWorldConfigurations = await browser.userScripts.getWorldConfigurations();
```

### Parameters

This function takes no parameters.

### Return value

A `Promise` fulfilled with an array of `userScripts.WorldProperties` objects. If the request fails, the promise is rejected with an error message.

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.userScripts.getWorldConfigurations`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/userScripts/getWorldConfigurations#browser_compatibility>_
