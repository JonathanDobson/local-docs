---
title: i18n.getSystemUILanguage()
slug: Mozilla/Add-ons/WebExtensions/API/i18n/getSystemUILanguage
page-type: webextension-api-function
browser-compat: webextensions.api.i18n.getSystemUILanguage
sidebar: addonsidebar
---

Returns the current UI locale of the operating system. This is different from `i18n.getUILanguage`, which returns the UI locale of the web browser.

## Syntax

```js-nolint
let systemUILanguage = await browser.i18n.getSystemUILanguage()
```

### Parameters

None.

### Return value

A [`Promise`](/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise) fulfilled with an `i18n.LanguageCode`.

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.i18n.getSystemUILanguage`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/i18n/getSystemUILanguage#browser_compatibility>_
