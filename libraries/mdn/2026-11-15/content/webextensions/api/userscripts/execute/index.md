---
title: userScripts.execute()
slug: Mozilla/Add-ons/WebExtensions/API/userScripts/execute
page-type: webextension-api-function
browser-compat: webextensions.api.userScripts.execute
sidebar: addonsidebar
---

Injects a user script into a target context (e.g., tab or frame).

> [!NOTE]
> By default, the injected script is executed at `document_idle`, or immediately if the page is loaded. If the `injectImmediately` property is set to `true`, the script injects without waiting, even if the page is loading.

## Syntax

```js-nolint
let executeUserScript = browser.userScripts.execute(
  injection, // object
);
```

### Parameters

- `injection`
  - : An object specifying what user scripts to inject, where, and how.
    - `injectImmediately` _(optional)_
      - : `boolean`. If set to `true`, the injection is triggered as soon as possible in the target context. This doesn't guarantee that the injection occurs before the page finishes loading, as the page may load before the script has reached the target.

    - `js`
      - : `array` of `userScripts.ScriptSource`. The scripts to inject into matching pages.
    - `target`
      - : An object that defines the target context scripts are injected into.
        - `allFrames` _(optional)_
          - : `boolean`. If set to `true`, the script is injected into all available frames. Defaults to `false`, in which the script is only injected into the top frame.
        - `documentIds` _(optional)_
          - : `array` of `string`. The IDs of the documents to inject into. Must not be specified if `frameIds` is set. See the [Work with documentId](/en-US/docs/Mozilla/Add-ons/WebExtensions/Work_with_documentId) article for more information.
        - `frameIds` _(optional)_
          - : `array` of `integer`. The IDs of the frames to inject into. Must not be specified if `documentIds` is set.
        - `tabId`
          - : `integer`. The ID of a tab to inject into.
    - `world` _(optional)_
      - : `userScripts.ExecutionWorld`. The execution environment to use to run the scripts. Defaults to `"USER_SCRIPT"`.
    - `worldId` _(optional)_
      - : `string`. ID of a user script world the script executes in. Only valid if `world` is `USER_SCRIPT` or omitted. If `worldId` is omitted, the script is executed in the default `USER_SCRIPT` world (""). Values with leading underscores (`_`) are reserved. The maximum length is 256 characters. A world can be used by several scripts as their execution environment. To configure the behavior of a world, pass its `worldId` to `userScripts.configureWorld` before the first script executes in that world.

### Return Value

A `Promise` fulfilled with an array of objects describing the outcome of the injection with these properties:

- `documentId`
  - : `string`. Document ID associated with the injection. See the [Work with documentId](/en-US/docs/Mozilla/Add-ons/WebExtensions/Work_with_documentId) article for more information.
- `error` _(optional)_
  - : `string`. Error message if any. This is mutually exclusive with `result`
- `frameId`
  - : `integer`. Frame ID associated with the injection.
- `result` _(optional)_
  - : `string`. Result of the script injection if any. This is mutually exclusive with `error`

## Examples

```js
await browser.userScripts.execute({
  js: [{ code: "console.log('Hello world!');" }],
  target: { tabId: 1 },
});
```

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.userScripts.execute`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/userScripts/execute#browser_compatibility>_
