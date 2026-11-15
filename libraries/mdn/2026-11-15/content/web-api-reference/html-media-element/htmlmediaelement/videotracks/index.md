---
title: "HTMLMediaElement: videoTracks property"
short-title: videoTracks
slug: Web/API/HTMLMediaElement/videoTracks
page-type: web-api-instance-property
browser-compat: api.HTMLMediaElement.videoTracks
---

The read-only **`videoTracks`**
property on `HTMLMediaElement` objects returns a
`VideoTrackList` object listing all of the `VideoTrack`
objects representing the media element's video tracks.

The returned list is _live_; that is, as tracks are added to and removed from
the media element, the list's contents change dynamically. Once you have a reference to
the list, you can monitor it for changes to detect when new video tracks are added or
existing ones removed. See [VideoTrackList events](/en-US/docs/Web/API/VideoTrackList#events)
to learn more about watching for changes to a media element's track list.

## Value

A `VideoTrackList` object representing the list of video tracks included
in the media element. The list of tracks can be accessed using array notation, or using
the object's `getTrackById()` method.

Each track is represented by a `VideoTrack` object which provides
information about the track.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.videoTracks`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/videoTracks#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.videoTracks`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/videoTracks#browser_compatibility>_

## See also

- `HTMLMediaElement`: Interface used to define the `HTMLMediaElement.videoTracks` property
- `<video>`
- `VideoTrack`, `VideoTrackList`
