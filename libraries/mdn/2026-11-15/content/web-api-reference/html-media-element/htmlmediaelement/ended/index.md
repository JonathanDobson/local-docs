---
title: "HTMLMediaElement: ended property"
short-title: ended
slug: Web/API/HTMLMediaElement/ended
page-type: web-api-instance-property
browser-compat: api.HTMLMediaElement.ended
---

The **`ended`** read-only property of the `HTMLMediaElement` interface indicates whether the media element has ended playback.

## Value

A boolean value which is `true` if the media contained in the
element has finished playing.

If the source of the media is a `MediaStream`, this value is
`true` if the value of the stream's `active` property is `false`.

## Examples

```js
const obj = document.createElement("video");
console.log(obj.ended); // false
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.ended`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/ended#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.ended`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/ended#browser_compatibility>_

## See also

- `HTMLMediaElement`: Interface used to define the `HTMLMediaElement.ended` property
- `MediaStream`
- `MediaStream.active`
