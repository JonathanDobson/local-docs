---
title: i18n.getPreferredSystemLanguages()
slug: Mozilla/Add-ons/WebExtensions/API/i18n/getPreferredSystemLanguages
page-type: webextension-api-function
browser-compat: webextensions.api.i18n.getPreferredSystemLanguages
sidebar: addonsidebar
---

Returns the preferred locales of the operating system. This is different from the locales set in the browser; to get those, use `i18n.getAcceptLanguages`.

## Syntax

```js-nolint
let preferredSystemLanguages = await browser.i18n.getPreferredSystemLanguages()
```

### Parameters

None.

### Return value

A [`Promise`](/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise) fulfilled with an array of `i18n.LanguageCode` strings.

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.i18n.getPreferredSystemLanguages`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/i18n/getPreferredSystemLanguages#browser_compatibility>_
