---
title: "HTMLMediaElement: currentSrc property"
short-title: currentSrc
slug: Web/API/HTMLMediaElement/currentSrc
page-type: web-api-instance-property
browser-compat: api.HTMLMediaElement.currentSrc
---

The **`currentSrc`** read-only property of the `HTMLMediaElement` interface contains the absolute URL of the chosen media resource. This could happen, for example, if the web server selects a media file based on the resolution of the user's display. The value is an empty string if the `networkState` property is `EMPTY`.

## Value

A string containing the absolute URL of the chosen media
source; this may be an empty string if `networkState` is `EMPTY`;
otherwise, it will be one of the resources listed by the
`HTMLSourceElement` contained within the media element, or the value of `src`
if no `<source>` element is provided.

## Examples

```js
const obj = document.createElement("video");
console.log(obj.currentSrc); // ""
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.currentSrc`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/currentSrc#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.currentSrc`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/currentSrc#browser_compatibility>_

## See also

- `HTMLMediaElement`: Interface used to define the `HTMLMediaElement.currentSrc` property
