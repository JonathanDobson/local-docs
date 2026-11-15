---
title: tabGroups
slug: Mozilla/Add-ons/WebExtensions/API/tabGroups
page-type: webextension-api
browser-compat: webextensions.api.tabGroups
sidebar: addonsidebar
---

This API enables extensions to modify and rearrange [tab groups](https://support.mozilla.org/en-US/kb/tab-groups).

Tab groups may persist across browser restarts as part of session restore. Tab groups in private browsing windows do not persist across restarts. When a tab group is restored, its `groupId` may differ from its original value.

The `tabGroups` API doesn't offer the ability to create, alter, or remove tab groups. Use:

- `tabs.group` and `tabs.ungroup` to create or remove groups.
- `tabs.move` to move tabs within, into, or out of a group.
- `tabs.remove` to close tabs in a group, and close the group if the tab was the last one in the group.
- `tabs.query` to query the position of a tab group within a window.

These APIs in the `tabs` namespace don't require any permissions.

## Permissions

To use this API, an extension must request the `"tabGroups"` [permission](/en-US/docs/Mozilla/Add-ons/WebExtensions/manifest.json/permissions) in its [`manifest.json`](/en-US/docs/Mozilla/Add-ons/WebExtensions/manifest.json) file. The `"tabGroups"` permission is not shown to users in permission prompts.

## Types

- `tabGroups.Color`
  - : The color of a tab group.
- `tabGroups.TabGroup`
  - : The state of a tab group.

## Properties

- `tabGroups.TAB_GROUP_ID_NONE`
  - : The tab group ID value returned when a tab isn't in a tab group.

## Functions

- `tabGroups.get()`
  - : Returns details about a tab group.
- `tabGroups.move()`
  - : Moves a tab group within or to another window.
- `tabGroups.query()`
  - : Returns all tab groups or finds tab groups with certain properties.
- `tabGroups.update()`
  - : Modifies the state of a tab group.

## Events

- `tabGroups.onCreated`
  - : Fires when a tab group is created.
- `tabGroups.onMoved`
  - : Fires when a tab group is moved within a window or to another window.
- `tabGroups.onRemoved`
  - : Fires when a tab group is removed.
- `tabGroups.onUpdated`
  - : Fires when a tab group is updated.

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.tabGroups`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/tabGroups#browser_compatibility>_

## See also

- `tabs.group()`
- `tabs.ungroup()`
- `tabs.query()`
- `tabs.Tab`
