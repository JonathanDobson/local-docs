---
title: "HTMLMediaElement: addTextTrack() method"
short-title: addTextTrack()
slug: Web/API/HTMLMediaElement/addTextTrack
page-type: web-api-instance-method
browser-compat: api.HTMLMediaElement.addTextTrack
---

The **`addTextTrack()`** method of the `HTMLMediaElement` interface creates a new `TextTrack` object and adds it to the media element. It fires an `addtrack` event on this media element's `textTracks`. This method can't be used on a `TextTrackList` interface, only an `HTMLMediaElement`.

## Syntax

```js-nolint
addTextTrack(kind)
addTextTrack(kind, label)
addTextTrack(kind, label, language)
```

### Parameters

- `kind`
  - : A string representing the `TextTrack.kind` property (`subtitles`, `captions`, `descriptions`, `chapters`, or `metadata`).
- `label`
  - : A string representing the `TextTrack.label` property.
- `language`
  - : A string representing the `TextTrack.language` property.

### Return value

The newly created `TextTrack` object.

### Exceptions

None.

## Examples

This example adds a new `TextTrack` with the `kind` set to `"subtitles"`, and adds a new `VTTCue` to that.

```js
const video = document.querySelector("video");
const newTrack = video.addTextTrack("subtitles");
newTrack.addCue(new VTTCue(3, 6, "Hello world!"));
console.log(newTrack.cues[0].text);
// "Hello world!"
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.addTextTrack`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/addTextTrack#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.addTextTrack`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/addTextTrack#browser_compatibility>_

## See also

- `TextTrack`
- [WebVTT API](/en-US/docs/Web/API/WebVTT_API)
- [Web media technologies](/en-US/docs/Web/Media)
- Learning: [Video and audio content](/en-US/docs/Learn_web_development/Core/Structuring_content/HTML_video_and_audio)
- [Using the Web Audio API](/en-US/docs/Web/API/Web_Audio_API/Using_Web_Audio_API)
