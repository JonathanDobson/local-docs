---
title: browserSettings.openSearchResultsInNewTabs
slug: Mozilla/Add-ons/WebExtensions/API/browserSettings/openSearchResultsInNewTabs
page-type: webextension-api-property
browser-compat: webextensions.api.browserSettings.openSearchResultsInNewTabs
sidebar: addonsidebar
---

A `BrowserSetting` object whose underlying value is a boolean.

If set to `true`, then when the user selects a term in the browser's search box, the search results are displayed in a new tab. If set to `false` (the default) the search results are shown in the current tab.

Note that this does not affect the behavior when selecting items from the omnibox/awesomebar, only the dedicated search box.

## Examples

Set the setting to `true`:

```js
function logResult(result) {
  console.log(`Setting was modified: ${result}`);
}

browser.browserSettings.openSearchResultsInNewTabs
  .set({ value: true })
  .then(logResult);
```

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.browserSettings.openSearchResultsInNewTabs`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/browserSettings/openSearchResultsInNewTabs#browser_compatibility>_
