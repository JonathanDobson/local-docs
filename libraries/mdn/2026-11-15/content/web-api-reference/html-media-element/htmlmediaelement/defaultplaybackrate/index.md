---
title: "HTMLMediaElement: defaultPlaybackRate property"
short-title: defaultPlaybackRate
slug: Web/API/HTMLMediaElement/defaultPlaybackRate
page-type: web-api-instance-property
browser-compat: api.HTMLMediaElement.defaultPlaybackRate
---

The **`HTMLMediaElement.defaultPlaybackRate`** property indicates the default playback rate for the media.

## Value

A double. `1.0` is "normal speed," values lower than `1.0` make the media play slower than normal, higher values make it play faster.

### Exceptions

- `NotSupportedError` `DOMException`
  - : Thrown if the specified value is not supported.

## Examples

```js
const obj = document.createElement("video");
console.log(obj.defaultPlaybackRate); // 1
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.defaultPlaybackRate`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/defaultPlaybackRate#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.defaultPlaybackRate`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/defaultPlaybackRate#browser_compatibility>_

## See also

- `HTMLMediaElement`: Interface used to define the `HTMLMediaElement.defaultPlaybackRate` property
