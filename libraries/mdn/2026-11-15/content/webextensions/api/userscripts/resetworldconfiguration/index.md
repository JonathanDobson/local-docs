---
title: userScripts.resetWorldConfiguration()
slug: Mozilla/Add-ons/WebExtensions/API/userScripts/resetWorldConfiguration
page-type: webextension-api-function
browser-compat: webextensions.api.userScripts.resetWorldConfiguration
sidebar: addonsidebar
---

Resets the configuration of a `USER_SCRIPT` world set by `userScripts.configureWorld` to the defaults specified in `userScripts.WorldProperties`. When the default world is reset, all worlds without an explicit configuration are also reset.

Changes to world configurations only apply to new instances of the world: A configuration won't apply to a world initialized by the execution of a user script in a document until the document is reloaded. However, the browser may revoke certain privileges when a configuration is updated. For example, message calls from a `USER_SCRIPT` world may fail when `messaging` is reset to `false`.

## Syntax

```js-nolint
let resettingWorldConfiguration = browser.userScripts.resetWorldConfiguration(
  worldId       // optional string
);
```

### Parameters

- `worldId` _(optional)_
  - : `string` The ID of the `USER_SCRIPT` world to reset. If omitted or empty, resets the configuration of the default world and all worlds without a configuration set by `userScripts.configureWorld`.

### Return value

A `Promise` fulfilled with no arguments if the world configuration is reset. If the request fails, the promise is rejected with an error message.

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.userScripts.resetWorldConfiguration`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/userScripts/resetWorldConfiguration#browser_compatibility>_
