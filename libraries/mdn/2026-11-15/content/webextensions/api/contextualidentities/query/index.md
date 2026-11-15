---
title: contextualIdentities.query()
slug: Mozilla/Add-ons/WebExtensions/API/contextualIdentities/query
page-type: webextension-api-function
browser-compat: webextensions.api.contextualIdentities.query
sidebar: addonsidebar
---

Gets information about all contextual identities, or about those contextual identities that match a given filter argument.

This is an asynchronous function that returns a [`Promise`](/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise).

## Syntax

```js-nolint
let getContext = browser.contextualIdentities.query(
  details                  // object
)
```

### Parameters

- `details`
  - : `object`. An object that can be used to filter the contextual identities returned. This may contain any of the following properties:
    - `name` _(optional)_
      - : `string`. Return only contextual identities with this name.

### Return value

A [`Promise`](/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise) that will be fulfilled with an array of `ContextualIdentity` objects, each describing a single identity. If the contextual identities feature is not enabled, the promise is rejected.

## Examples

Retrieve all contextual identities, and log their names:

```js
function onGot(contexts) {
  for (const context of contexts) {
    console.log(`Name: ${context.name}`);
  }
}

function onError(error) {
  console.error(error);
}

browser.contextualIdentities.query({}).then(onGot, onError);
```

Retrieve all contextual identities whose names are "my-thing", and log their names:

```js
function onGot(contexts) {
  for (const context of contexts) {
    console.log(`Name: ${context.name}`);
  }
}

function onError(error) {
  console.error(error);
}

browser.contextualIdentities
  .query({
    name: "my-thing",
  })
  .then(onGot, onError);
```

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.contextualIdentities.query`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/contextualIdentities/query#browser_compatibility>_
