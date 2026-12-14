---
title: action.openPopup()
slug: Mozilla/Add-ons/WebExtensions/API/action/openPopup
page-type: webextension-api-function
browser-compat: webextensions.api.action.openPopup
sidebar: addonsidebar
---

Open the browser action's popup.

> [!NOTE]
> This API is available in Manifest V3 or higher.

## Syntax

```js-nolint
browser.action.openPopup(
  options // optional object
)
```

### Parameters

- `details` _(optional)_
  - : An object with these properties:
    - `windowId` _(optional)_
      - : `integer`. Window to open the popup in. Defaults to the focused (active) window. In Chrome and from Firefox 149, if the window ID is for an unfocused window, the API call is rejected. A window can be focused by calling `windows.update` with `focused: true`.

### Return value

A [`Promise`](/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise) that resolves with no arguments. If the popup isn't opened, rejects with an error message.

## Examples

Open the popup when the user selects a context menu item:

```js
browser.menus.create({
  id: "open-popup",
  title: "open popup",
  contexts: ["all"],
});

browser.menus.onClicked.addListener(() => {
  browser.action.openPopup();
});
```

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.action.openPopup`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/action/openPopup#browser_compatibility>_
