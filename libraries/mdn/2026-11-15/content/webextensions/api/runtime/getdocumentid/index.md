---
title: runtime.getDocumentId()
slug: Mozilla/Add-ons/WebExtensions/API/runtime/getDocumentId
page-type: webextension-api-function
browser-compat: webextensions.api.runtime.getDocumentId
sidebar: addonsidebar
---

Returns the document ID of any window global or frame element. See the [Work with documentId](/en-US/docs/Mozilla/Add-ons/WebExtensions/Work_with_documentId) article for more information.

## Syntax

```js-nolint
let documentId = browser.runtime.getDocumentId(
  target               // object
)
```

### Parameters

- `target`
  - : A WindowProxy or a browsing context container `element` (iframe, frame, embed, or object) for the target frame.

### Return value

Returns the document UUID of the target. Throws an error if the window or frame was unloaded.

## Examples

This code gets the document IDs of the top-level frame and its child frames:

```js
const documentId = browser.runtime.getDocumentId(window);
const frameDocumentId = browser.runtime.getDocumentId(
  document.querySelector("iframe"),
);
```

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.runtime.getDocumentId`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/runtime/getDocumentId#browser_compatibility>_
