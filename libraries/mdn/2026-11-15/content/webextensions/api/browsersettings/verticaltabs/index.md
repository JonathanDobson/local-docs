---
title: browserSettings.verticalTabs
slug: Mozilla/Add-ons/WebExtensions/API/browserSettings/verticalTabs
page-type: webextension-api-property
browser-compat: webextensions.api.browserSettings.verticalTabs
sidebar: addonsidebar
---

A `BrowserSetting` object that represents whether the browser has vertical tabs enabled. The object's underlying value is a boolean.

## Examples

Set the setting to `false`, reverting to horizontal tabs:

```js
browser.browserSettings.verticalTabs
  .set({ value: false })
  .then((result) => console.log(`Tabs setting was modified: ${result}`));
```

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.browserSettings.verticalTabs`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/browserSettings/verticalTabs#browser_compatibility>_
