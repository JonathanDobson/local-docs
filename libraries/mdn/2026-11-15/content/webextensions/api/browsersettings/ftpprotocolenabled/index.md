---
title: browserSettings.ftpProtocolEnabled
slug: Mozilla/Add-ons/WebExtensions/API/browserSettings/ftpProtocolEnabled
page-type: webextension-api-property
browser-compat: webextensions.api.browserSettings.ftpProtocolEnabled
sidebar: addonsidebar
---

A `BrowserSetting` object that determines whether the FTP protocol is enabled in the browser.

The underlying value is a boolean.

> [!NOTE]
> From Firefox version 88 this setting is read-only.

## Examples

Toggle the setting:

```js
function toggleAllowFtp() {
  function toggle(current) {
    console.log(`Current value: ${current.value}`);
    browser.browserSettings.ftpProtocolEnabled.set({ value: !current.value });
  }

  browser.browserSettings.ftpProtocolEnabled.get({}).then(toggle);
}

browser.browserAction.onClicked.addListener(() => {
  toggleAllowFtp();
});
```

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.browserSettings.ftpProtocolEnabled`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/browserSettings/ftpProtocolEnabled#browser_compatibility>_
