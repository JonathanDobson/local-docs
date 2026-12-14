---
title: "HTMLMediaElement: duration property"
short-title: duration
slug: Web/API/HTMLMediaElement/duration
page-type: web-api-instance-property
browser-compat: api.HTMLMediaElement.duration
---

The _read-only_ `HTMLMediaElement`
property **`duration`** indicates the length of the element's
media in seconds.

## Value

A double-precision floating-point value indicating the duration of the media in
seconds. If no media data is available, the value `NaN` is returned. If the
element's media doesn't have a known duration—such as for live media streams—the value
of `duration` is `Infinity`.

## Examples

```js
const obj = document.createElement("video");
console.log(obj.duration); // NaN
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.duration`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/duration#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.duration`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/duration#browser_compatibility>_

## See also

- [Web media technologies](/en-US/docs/Web/Media)
- `HTMLMediaElement.currentTime`: The current playback position of the
  media
- The `<audio>` and `<video>` elements
