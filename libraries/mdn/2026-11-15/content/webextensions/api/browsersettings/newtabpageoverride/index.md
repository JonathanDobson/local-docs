---
title: browserSettings.newTabPageOverride
slug: Mozilla/Add-ons/WebExtensions/API/browserSettings/newTabPageOverride
page-type: webextension-api-property
browser-compat: webextensions.api.browserSettings.newTabPageOverride
sidebar: addonsidebar
---

A `BrowserSetting` object that can be used to get a string representing the URL for the "new tab" page: that is, the page that's loaded when the user opens a new empty tab.

Note that this is a read-only setting.

## Examples

Get the current value of the new tab URL:

```js
browser.browserSettings.newTabPageOverride.get({}).then((result) => {
  console.log(result.value);
});
```

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.browserSettings.newTabPageOverride`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/browserSettings/newTabPageOverride#browser_compatibility>_
