---
title: userScripts.WorldProperties
slug: Mozilla/Add-ons/WebExtensions/API/userScripts/WorldProperties
page-type: webextension-api-type
browser-compat: webextensions.api.userScripts.WorldProperties
sidebar: addonsidebar
---

The configuration of a `USER_SCRIPT` execution environment. Used in `userScripts.configureWorld` and `userScripts.getWorldConfigurations`.

## Type

Values of this type are an object containing these properties:

- `worldId` _(optional)_
  - : `string`. The identifier for the world. Values with leading underscores (`_`) are reserved. The maximum length is 256 characters. Defaults to the default `USER_SCRIPT` world (""). To run a user script in this world, pass this value as the `worldId` property in `userScripts.RegisteredUserScript` when registering or updating a user script.
- `csp` _(optional)_
  - : `string`. The world's Content Security Policy (CSP). Defaults to the [default CSP for content scripts](/en-US/docs/Mozilla/Add-ons/WebExtensions/Content_Security_Policy#csp_for_content_scripts), which prohibits dynamic code execution, such as `eval()`.
- `messaging` _(optional)_
  - : `boolean`. Whether the `runtime.sendMessage` and `runtime.connect` methods are exposed to the user script world. Defaults to hiding these messaging APIs. The `runtime.onUserScriptMessage` and `runtime.onUserScriptConnect` event handlers are triggered when these methods are called.

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.userScripts.WorldProperties`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/userScripts/WorldProperties#browser_compatibility>_
