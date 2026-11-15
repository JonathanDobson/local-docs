---
title: theme
slug: Mozilla/Add-ons/WebExtensions/API/theme
page-type: webextension-api
browser-compat: webextensions.api.theme
sidebar: addonsidebar
---

Enables browser extensions to get details of the browser's theme and update the theme.

You can use this API to include a theme in your extension, which you define as a `theme.Theme` and apply using `theme.update()`. You cannot include a static theme in your extension, defined with the ["theme"](/en-US/docs/Mozilla/Add-ons/WebExtensions/manifest.json/theme) manifest key. The "theme" manifest key is used to define static themes only. See [Themes](https://extensionworkshop.com/documentation/themes/) on Extension Workshop for more information.

## Types

- `theme.Theme`
  - : Represents the content of a theme.

## Functions

- `theme.getCurrent()`
  - : Gets the current browser theme.
- `theme.update()`
  - : Updates the browser's theme.
- `theme.reset()`
  - : Removes any theme updates made in a call to `theme.update()`.

## Events

- `theme.onUpdated`
  - : Fired when the browser theme changes.

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.theme`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/theme#browser_compatibility>_
