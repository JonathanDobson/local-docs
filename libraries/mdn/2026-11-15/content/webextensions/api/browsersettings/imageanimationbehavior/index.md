---
title: browserSettings.imageAnimationBehavior
slug: Mozilla/Add-ons/WebExtensions/API/browserSettings/imageAnimationBehavior
page-type: webextension-api-property
browser-compat: webextensions.api.browserSettings.imageAnimationBehavior
sidebar: addonsidebar
---

A `BrowserSetting` object that can be used to change the way the browser handles animated images, such as GIFs.

The underlying value is a string that can take one of three values:

- "normal": the default. Play animated images as normal.
- "none": don't animate images at all.
- "once": play the animation once.

## Examples

Disable animated images:

```js
browser.browserSettings.imageAnimationBehavior.set({ value: "none" });
```

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.browserSettings.imageAnimationBehavior`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/browserSettings/imageAnimationBehavior#browser_compatibility>_
