---
title: "HTMLMediaElement: autoplay property"
short-title: autoplay
slug: Web/API/HTMLMediaElement/autoplay
page-type: web-api-instance-property
browser-compat: api.HTMLMediaElement.autoplay
---

The **`HTMLMediaElement.autoplay`**
property reflects the [`autoplay`](/en-US/docs/Web/HTML/Reference/Elements/video#autoplay) HTML attribute, indicating
whether playback should automatically begin as soon as enough media is available to do
so without interruption.

A media element whose source is a `MediaStream` and whose
`autoplay` property is `true` will begin playback when it becomes
active (that is, when `MediaStream.active` becomes `true`).

> [!NOTE]
> Sites which automatically play audio (or videos with an audio
> track) can be an unpleasant experience for users, so it should be avoided when
> possible. If you must offer autoplay functionality, you should make it opt-in
> (requiring a user to specifically enable it). However, autoplay can be useful when
> creating media elements whose source will be set at a later time, under user control.

For a much more in-depth look at autoplay, autoplay blocking, and how to respond when
autoplay is blocked by the user's browser, see our article [Autoplay guide for media and Web Audio APIs](/en-US/docs/Web/Media/Guides/Autoplay).

## Value

A boolean value which is `true` if the media element will
begin playback as soon as enough content has loaded to allow it to do so without
interruption.

> [!NOTE]
> Some browsers offer users the ability to override
> `autoplay` in order to prevent disruptive audio or video from playing
> without permission or in the background. Do not rely on `autoplay` actually
> starting playback and instead use `play`
> event.

## Examples

```html
<video id="video" controls>
  <source
    src="https://player.vimeo.com/external/250688977.sd.mp4?s=d14b1f1a971dde13c79d6e436b88a6a928dfe26b&profile_id=165" />
</video>
```

```js
// Disable autoplay (recommended)
// false is the default value
document.querySelector("#video").autoplay = false;
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.autoplay`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/autoplay#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.autoplay`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/autoplay#browser_compatibility>_

## See also

- `HTMLMediaElement`: Interface used to define the `HTMLMediaElement.autoplay` property
- `<audio>`, `<video>`
