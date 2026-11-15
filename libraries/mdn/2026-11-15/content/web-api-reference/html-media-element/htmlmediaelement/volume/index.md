---
title: "HTMLMediaElement: volume property"
short-title: volume
slug: Web/API/HTMLMediaElement/volume
page-type: web-api-instance-property
browser-compat: api.HTMLMediaElement.volume
---

The **`HTMLMediaElement.volume`** property sets the volume at
which the media will be played.

## Value

A number between 0 and 1, where 0 is effectively muted, and 1 is the loudest possible value.

## Examples

```js
const obj = document.createElement("audio");
console.log(obj.volume); // 1
obj.volume = 0.75;
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.volume`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/volume#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.volume`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/volume#browser_compatibility>_

## See also

- `HTMLMediaElement`: Interface used to define the `HTMLMediaElement.volume` property
- `HTMLMediaElement.muted`
