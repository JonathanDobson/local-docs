---
title: "HTMLMediaElement: controlsList property"
short-title: controlsList
slug: Web/API/HTMLMediaElement/controlsList
page-type: web-api-instance-property
browser-compat: api.HTMLMediaElement.controlsList
---

The **`controlsList`** read-only property of the `HTMLMediaElement` interface returns a DOMTokenList that helps the user agent select what controls to show on the media element whenever the user agent shows its own set of controls. The DOMTokenList takes one or more of three possible values: `nodownload`, `nofullscreen`, and `noremoteplayback`.

## Value

A `DOMTokenList`.

The value of `controlsList` can be set by passing a string representing the `DOMTokenList`'s `value` property.

## Examples

### Getting the controlsList property

The `controlsList` property returns a `DOMTokenList` object containing the current set value.

```js
const video = document.createElement("video");
console.log(video.controlsList.value); // ""

video.controlsList.add("noremoteplayback");
console.log(video.controlsList.value); // "noremoteplayback"
```

### Setting the controlsList property

You can also modify `controlsList` by directly setting it to a string containing the new value.

```js
const audio = document.createElement("audio");
audio.controlsList = "nodownload";
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.controlsList`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/controlsList#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.controlsList`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/controlsList#browser_compatibility>_

## See also

- [Chrome HTMLMediaElement controlsList Sample](https://googlechrome.github.io/samples/media/controlslist.html)
