---
title: "HTMLMediaElement: disableRemotePlayback property"
short-title: disableRemotePlayback
slug: Web/API/HTMLMediaElement/disableRemotePlayback
page-type: web-api-instance-property
browser-compat: api.HTMLMediaElement.disableRemotePlayback
---

The **`disableRemotePlayback`** property of the `HTMLMediaElement` interface determines whether the media element is allowed to have a remote playback UI.

## Value

A boolean value indicating whether the media element may have a remote playback
UI. (`false` means "not disabled", which means "enabled")

## Example

```js
const obj = document.createElement("audio");
obj.disableRemotePlayback = true;
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.disableRemotePlayback`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/disableRemotePlayback#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.disableRemotePlayback`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/disableRemotePlayback#browser_compatibility>_

## See also

- [The `disableremoteplayback` attribute of the `<audio>` element](/en-US/docs/Web/HTML/Reference/Elements/audio#disableremoteplayback)
- [The `disableremoteplayback` attribute of the `<video>` element](/en-US/docs/Web/HTML/Reference/Elements/video#disableremoteplayback)
