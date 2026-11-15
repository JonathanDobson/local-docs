---
title: "HTMLMediaElement: played property"
short-title: played
slug: Web/API/HTMLMediaElement/played
page-type: web-api-instance-property
browser-compat: api.HTMLMediaElement.played
---

The **`played`** read-only property of the `HTMLMediaElement` interface indicates the time ranges the resource, an `<audio>` or `<video>` media file, has played. It returns a new `TimeRanges` object that contains the ranges of the media source that the browser has played, if any, at the time the attribute is evaluated.

## Value

A `TimeRanges` object; representing the time ranges that have been played.

## Examples

```js
const media = document.querySelector("audio");
const playedTimeRanges = media.played;
let timePlayed = 0;
// calculate the total time the media has played
for (let i = 0; i < playedTimeRanges.length; i++) {
  timePlayed += playedTimeRanges.end(i) - playedTimeRanges.start(i);
}
console.log(`The media played for a total of ${timePlayed} seconds.`);
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.played`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/played#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.played`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/played#browser_compatibility>_

## See also

- `seeked` event
- `progress` event
- `HTMLMediaElement.seekable`
- `HTMLMediaElement.buffered`
- `HTMLVideoElement`
- `HTMLAudioElement`
