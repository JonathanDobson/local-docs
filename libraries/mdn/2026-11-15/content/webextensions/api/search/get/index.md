---
title: search.get()
slug: Mozilla/Add-ons/WebExtensions/API/search/get
page-type: webextension-api-function
browser-compat: webextensions.api.search.get
sidebar: addonsidebar
---

Gets an array of all installed search engines.

Each search engine returned is identified with a name, which you can pass into `search.search()` to use that particular engine to make a search.

This is an asynchronous function that returns a [`Promise`](/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise).

## Syntax

```js-nolint
let gettingEngines = browser.search.get()
```

### Parameters

None.

### Return value

A [`Promise`](/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise) that will be fulfilled with an [array](/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array) of search engine objects. Each search engine object may contain the following properties:

- `name`
  - : `string`. The search engine's name.
- `isDefault`
  - : `boolean`. `true` if the search engine is the default. Only one search engine can be the default at any given time.
- `alias` _(optional)_
  - : `string`. If a search engine has an alias, the user can search with a particular search engine by entering the alias in address bar before the search term. For example, if the Wikipedia engine has an alias "wk", the user can search Wikipedia for pandas by entering "wk pandas" in the address bar. The alias is sometimes also called a "keyword".
- `favIconUrl` _(optional)_
  - : `string`. The search engine's icon, as a data: URL.

## Examples

Get all installed search engines:

```js
function retrieved(results) {
  console.log(`There were: ${results.length} search engines retrieved.`);
  const defaultEngine = results.find((searchEngine) => searchEngine.isDefault);
  console.log(`The default search engine is ${defaultEngine.name}.`);
  for (const searchEngine of results) {
    console.log(searchEngine.name);
  }
}

browser.search.get().then(retrieved);
```

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.search.get`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/search/get#browser_compatibility>_
