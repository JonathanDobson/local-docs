---
title: userScripts.RegisteredUserScript
slug: Mozilla/Add-ons/WebExtensions/API/userScripts/RegisteredUserScript
page-type: webextension-api-type
browser-compat: webextensions.api.userScripts.RegisteredUserScript
sidebar: addonsidebar
---

An object representing registered user scripts. Returned by `userScripts.getScripts()` and used as input to `userScripts.register()` and `userScripts.update()`.

## Type

Values of this type are an object containing these properties:

- `allFrames` _(optional)_
  - : `boolean`. If `allFrames` is `true`, the script is injected into all of a page's frames. By default, it's `false` and the script is only injected into the top frame.
- `id`
  - : `string`. The ID of a user script. This property must not start with a '\_', which is reserved as a prefix for generated script IDs.
- `js` _(optional)_ for `userScripts.update()` calls, required for `userScripts.register()`
  - : `array` of `userScripts.ScriptSource`. The scripts to inject into matching pages.
- `matches` _(optional)_
  - : `array` of `string`. [Match patterns](/en-US/docs/Mozilla/Add-ons/WebExtensions/Match_patterns) for the pages to run the script in. `matches` or `includeGlobs` must be specified in `userScripts.register()` calls.
- `excludeMatches` _(optional)_
  - : `array` of `string`. [Match patterns](/en-US/docs/Mozilla/Add-ons/WebExtensions/Match_patterns) for pages that the script must not be run in.
- `includeGlobs` _(optional)_
  - : `string`. [Glob patterns](/en-US/docs/Mozilla/Add-ons/WebExtensions/manifest.json/content_scripts#globs) for the pages to run the script in. `matches` or `includeGlobs` must be specified in `userScripts.register()` calls.
- `excludeGlobs` _(optional)_
  - : `string`. [Glob patterns](/en-US/docs/Mozilla/Add-ons/WebExtensions/manifest.json/content_scripts#globs) for pages that the script must not be run in.
- `runAt` _(optional)_
  - : `extensionTypes.RunAt`. The earliest the script is injected into a tab. Defaults to `"document_idle"`.
- `world` _(optional)_
  - : `userScripts.ExecutionWorld`. The execution environment to use to run the scripts. Defaults to `"USER_SCRIPT"`.
- `worldId` _(optional)_
  - : `string`. ID of a user script world the script executes in. Only valid if `world` is `USER_SCRIPT` or omitted. If `worldId` is omitted, the script is executed in the default `USER_SCRIPT` world (""). Values with leading underscores (`_`) are reserved. The maximum length is 256 characters. A world can be used by several scripts as their execution environment. To configure the behavior of a world, pass its `worldId` to `userScripts.configureWorld` before the first script executes in that world.

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.userScripts.RegisteredUserScript`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/userScripts/RegisteredUserScript#browser_compatibility>_
