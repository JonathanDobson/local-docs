---
title: Command
slug: Mozilla/Add-ons/WebExtensions/API/commands/Command
page-type: webextension-api-type
browser-compat: webextensions.api.commands.Command
sidebar: addonsidebar
---

Information about the settings for the commands specified in the [`commands` manifest.json key](/en-US/docs/Mozilla/Add-ons/WebExtensions/manifest.json/commands).

An array of these objects is returned from `commands.getAll()`.

## Type

A value of this type is an object containing these properties for the commands:

- `name`
  - : `string`. Name of the command. This is passed into the `commands.onCommand` event listener.
- `description` _(optional)_
  - : `string`. Description of the command. This is used to explain to the user what this command does.
- `shortcut` _(optional)_
  - : `string`. Keys used to execute the command, specified as a string. See the [shortcut values](/en-US/docs/Mozilla/Add-ons/WebExtensions/manifest.json/commands#shortcut_values) section of the `commands` manifest key documentation for more details.

`description` and `shortcut` reflect the values given in the `commands` manifest.json key unless they have been updated with `commands.update()` or, in the case of the shortcut, customized by the user.

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.commands.Command`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/commands/Command#browser_compatibility>_

> [!NOTE]
> This API is based on Chromium's [`chrome.commands`](https://developer.chrome.com/docs/extensions/reference/api/commands) API.
