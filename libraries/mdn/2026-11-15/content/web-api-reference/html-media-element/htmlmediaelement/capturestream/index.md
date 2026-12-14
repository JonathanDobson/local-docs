---
title: "HTMLMediaElement: captureStream() method"
short-title: captureStream()
slug: Web/API/HTMLMediaElement/captureStream
page-type: web-api-instance-method
browser-compat: api.HTMLMediaElement.captureStream
---

The **`captureStream()`** method of the `HTMLMediaElement` interface returns a `MediaStream` object that streams a real-time capture of the content being rendered in the media element.

This can be used, for example, as a source for a [WebRTC](/en-US/docs/Web/API/WebRTC_API) `RTCPeerConnection`.

## Syntax

```js-nolint
captureStream()
```

### Parameters

None.

### Return value

A `MediaStream` object which can be used as a source for audio and/or video data by other media processing code, or as a source for [WebRTC](/en-US/docs/Glossary/WebRTC).

## Examples

### Basic usage

In this example, an event handler is established so that clicking a button starts capturing the contents of a media element with the ID `"playback"` into a `MediaStream`.
The stream can then be used for other purposes, such as a WebRTC stream to share prerecorded videos with another person during a video call.

```js
document.querySelector(".playAndRecord").addEventListener("click", () => {
  const playbackElement = document.getElementById("playback");
  const captureStream = playbackElement.captureStream();
  playbackElement.play();
});
```

See [Recording a media element](/en-US/docs/Web/API/MediaStream_Recording_API/Recording_a_media_element) for a longer and more intricate example and explanation.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.captureStream`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/captureStream#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.captureStream`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/captureStream#browser_compatibility>_

## See also

- [Recording a media element](/en-US/docs/Web/API/MediaStream_Recording_API/Recording_a_media_element)
- [MediaStream Recording API](/en-US/docs/Web/API/MediaStream_Recording_API)
- `HTMLCanvasElement.captureStream()`
- `MediaStream`
- [WebRTC API](/en-US/docs/Web/API/WebRTC_API)
