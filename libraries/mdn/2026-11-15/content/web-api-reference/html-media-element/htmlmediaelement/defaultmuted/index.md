---
title: "HTMLMediaElement: defaultMuted property"
short-title: defaultMuted
slug: Web/API/HTMLMediaElement/defaultMuted
page-type: web-api-instance-property
browser-compat: api.HTMLMediaElement.defaultMuted
---

The **`HTMLMediaElement.defaultMuted`** property reflects the [`muted`](/en-US/docs/Web/HTML/Reference/Elements/video#muted) HTML attribute, which indicates whether the media element's audio output should be muted by default. This property has no dynamic effect. To mute and unmute the audio output, use the `muted` property.

## Value

A boolean value. A value of `true` means that the audio output will be muted by default.

## Examples

```js
const videoEle = document.createElement("video");
videoEle.defaultMuted = true;
console.log(videoEle.outerHTML); // <video muted=""></video>
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.defaultMuted`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/defaultMuted#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.defaultMuted`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/defaultMuted#browser_compatibility>_

## See also

- `HTMLMediaElement`: Interface used to define the `HTMLMediaElement.defaultMuted` property
- `HTMLMediaElement.muted`
- `HTMLMediaElement.volume`
