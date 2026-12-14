---
title: "HTMLMediaElement: canPlayType() method"
short-title: canPlayType()
slug: Web/API/HTMLMediaElement/canPlayType
page-type: web-api-instance-method
browser-compat: api.HTMLMediaElement.canPlayType
---

The `HTMLMediaElement` method **`canPlayType()`** reports how likely it is that the current browser will be able to play media of a given [MIME type](/en-US/docs/Web/HTTP/Guides/MIME_types).

## Syntax

```js-nolint
canPlayType(type)
```

### Parameters

- `type`
  - : A string specifying the [MIME type](/en-US/docs/Web/HTTP/Guides/MIME_types) of the media and (optionally) a [`codecs` parameter](/en-US/docs/Web/Media/Guides/Formats/codecs_parameter) containing a comma-separated list of the supported codecs.

### Return value

A string indicating how likely it is that the media can be played.
The string will be one of the following values:

- `""` (empty string)
  - : The media cannot be played on the current device.
- `probably`
  - : The media is probably playable on this device.
- `maybe`
  - : There is not enough information to determine whether the media can play (until playback is actually attempted).

## Examples

```js
let obj = document.createElement("video");
console.log(obj.canPlayType("video/mp4")); // "maybe"
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.canPlayType`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/canPlayType#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.canPlayType`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/canPlayType#browser_compatibility>_

## See also

- `HTMLMediaElement`: Interface used to define the `HTMLMediaElement.canPlayType()` method
- `MediaCapabilities`
- [Handling media support issues in web content](/en-US/docs/Web/Media/Guides/Formats/Support_issues)
- [Media type and format guide](/en-US/docs/Web/Media/Guides/Formats)
- [Codecs in common media types](/en-US/docs/Web/Media/Guides/Formats/codecs_parameter)
