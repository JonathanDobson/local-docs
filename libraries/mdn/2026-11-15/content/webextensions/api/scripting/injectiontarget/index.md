---
title: scripting.InjectionTarget
slug: Mozilla/Add-ons/WebExtensions/API/scripting/InjectionTarget
page-type: webextension-api-type
browser-compat: webextensions.api.scripting.InjectionTarget
sidebar: addonsidebar
---

This object contains details specifying the injection target for CSS and JavaScript. Its used in `scripting.executeScript()`, `scripting.insertCSS()`, and `scripting.removeCSS()`.

## Type

Values of this type are objects. They contain these properties:

- `allFrames` _(optional)_
  - : `boolean`. Whether the script or CSS is injected into all frames within the tab. Defaults to `false`. Cannot be `true` if `frameIds` is specified.

- `documentIds` _(optional)_
  - : `array` of `string`. The IDs of the documents to inject into. Must not be specified if `frameIds` is set. See the [Work with documentId](/en-US/docs/Mozilla/Add-ons/WebExtensions/Work_with_documentId) article for more information.

- `frameIds` _(optional)_
  - : `array` of `number`. Array of the IDs of the frames to inject into. Must not be specified if `documentIds` is set.

- `tabId`
  - : `number`. The ID of the tab to inject into.

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.scripting.InjectionTarget`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/scripting/InjectionTarget#browser_compatibility>_

> [!NOTE]
> This API is based on Chromium's [`chrome.scripting`](https://developer.chrome.com/docs/extensions/reference/api/scripting#type-InjectionTarget) API.
