---
title: browserSettings.cacheEnabled
slug: Mozilla/Add-ons/WebExtensions/API/browserSettings/cacheEnabled
page-type: webextension-api-property
browser-compat: webextensions.api.browserSettings.cacheEnabled
sidebar: addonsidebar
---

A `BrowserSetting` object that can be used to globally enable or disable the browser cache.

The underlying value is a boolean.

## Examples

Getting the current value of this setting:

```js
function logResult(result) {
  console.log(`Current value: ${result.value}`);
  console.log(`Current level of control: ${result.levelOfControl}`);
}

browser.browserSettings.cacheEnabled.get({}).then(logResult);
```

Disabling the browser cache:

```js
function logResult(result) {
  console.log(`Setting was modified: ${result}`);
}

browser.browserSettings.cacheEnabled.set({ value: false }).then(logResult);
```

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.browserSettings.cacheEnabled`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/browserSettings/cacheEnabled#browser_compatibility>_
