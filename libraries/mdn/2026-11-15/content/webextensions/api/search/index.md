---
title: search
slug: Mozilla/Add-ons/WebExtensions/API/search
page-type: webextension-api
browser-compat: webextensions.api.search
sidebar: addonsidebar
---

Use the search API to retrieve the installed search engines and execute searches.

To use this API you need to have the `"search"` [permission](/en-US/docs/Mozilla/Add-ons/WebExtensions/manifest.json/permissions).

When choosing between `search.query()` and `search.search()`, consider the following:

- `search.query()` is available in most major browsers, making it ideal for use in cross-browser extensions. However, it can only issue searches against the browser's default search engine.
- `search.search()` is available only in Firefox. However, it has the advantage of being able to issue a search against any search engine installed in the browser.

## Functions

- `search.get()`
  - : Retrieve all search engines.
- `search.query()`
  - : Search using the browser's default search engine.
- `search.search()`
  - : Search using a specified search engine.

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.search`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/search#browser_compatibility>_
