---
title: tabGroups.move()
slug: Mozilla/Add-ons/WebExtensions/API/tabGroups/move
page-type: webextension-api-function
browser-compat: webextensions.api.tabGroups.move
sidebar: addonsidebar
---

Moves a tab group within or to another window. Groups can't be moved before a pinned tab or inside another tab group.

## Syntax

```js-nolint
let movedTabGroup = await browser.tabGroups.move(
    groupId,                // integer
    moveProperties          // object
);
```

### Parameters

- `groupId`
  - : `integer` The ID of the tab group to move.

- `moveProperties`
  - : An object containing details of the location to move the tab group to.
    - `index`
      - : `integer`. The position to move the group to. After moving, the first tab in the tab group is at this index in the tab strip. Use -1 to place the group at the end of the window.
    - `windowId` _(optional)_
      - : `integer`. The window to move the group to. Defaults to the window the group is in. Groups can only be moved to and from windows with `windows.WindowType` type `"normal"`.

### Return value

A [`Promise`](/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise) fulfilled with a `tabGroups.TabGroup` object. If the request fails, the promise is rejected with an error message.

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.tabGroups.move`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/tabGroups/move#browser_compatibility>_
