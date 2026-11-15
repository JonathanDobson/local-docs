---
title: userScripts.register()
slug: Mozilla/Add-ons/WebExtensions/API/userScripts/register
page-type: webextension-api-function
browser-compat: webextensions.api.userScripts.register
sidebar: addonsidebar
---

Registers user scripts for the extension.

## Syntax

```js-nolint
let registeredUserScript = browser.userScripts.register(
  scripts       // array of objects
)
```

### Parameters

- `scripts`
  - : `array` of `userScripts.RegisteredUserScript`. Details of user scripts to register.

    Each `userScripts.RegisteredUserScript` object must contain the `js` property as a non-empty array and a non-empty array in either `matches` or `includeGlobs`.

### Return value

A `Promise` fulfilled with no arguments if all the requested user scripts are registered. If any user scripts fail to register or the request fails for another reason, none of the scripts are registered, and the promise is rejected with an error message.

## Examples

This snippet registers hello world code into the `"myScriptId"` execution world to run in all websites matching `"*://example.com/*"`.

```js
await browser.userScripts.register([
  {
    worldId: "myScriptId",
    js: [{ code: "console.log('Hello world!');" }],
    matches: ["*://example.com/*"],
  },
]);
```

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.userScripts.register`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/userScripts/register#browser_compatibility>_
