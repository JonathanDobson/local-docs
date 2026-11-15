---
title: "HTMLMediaElement: load() method"
short-title: load()
slug: Web/API/HTMLMediaElement/load
page-type: web-api-instance-method
browser-compat: api.HTMLMediaElement.load
---

The `HTMLMediaElement` method
**`load()`** resets the media element to its initial state and
begins the process of selecting a media source and loading the media in preparation
for playback to begin at the beginning.

The amount of media data that is
prefetched is determined by the value of the element's [`preload`](/en-US/docs/Web/HTML/Reference/Elements/video#preload) attribute.

This method is generally only useful when you've made dynamic changes to the set of
sources available for the media element, either by changing the element's
[`src`](/en-US/docs/Web/HTML/Reference/Elements/video#src) attribute or by adding or removing
`<source>` elements nested within the media element itself.
`load()` will reset the element and rescan the available sources, thereby
causing the changes to take effect.

## Syntax

```js-nolint
load()
```

### Parameters

None.

### Return value

None (`undefined`).

## Usage notes

Calling `load()` aborts all ongoing operations involving this media element,
then begins the process of selecting and loading an appropriate media resource given the
options specified in the `<audio>` or `<video>` element
and its [`src`](/en-US/docs/Web/HTML/Reference/Elements/video#src) attribute or child `<source>`
element(s). This is described in more detail in the
[HTML video and audio](/en-US/docs/Learn_web_development/Core/Structuring_content/HTML_video_and_audio#using_multiple_source_formats_to_improve_compatibility) page.

The process of aborting any ongoing activities will cause any outstanding
`Promise`s returned by `play()` being
fulfilled or rejected as appropriate based on their status before the loading of new
media can begin. Pending play promises are aborted with an `"AbortError"`
`DOMException`.

Appropriate events will be sent to the media element itself as the load process
proceeds:

- If the element is already in the process of loading media, that load process is
  aborted and the **`abort`** event is sent.
- If the element has already been initialized with media, the
  **`emptied`** event is sent.
- If resetting the playback position to the beginning of the media actually changes
  the playback position (that is, it was not already at the beginning), a
  **`timeupdate`** event is sent.
- Once media has been selected and loading is ready to begin, the
  **`loadstart`** event is delivered.
- From this point onward, events are sent just like any media load.

## Examples

This example finds a `<video>` element in the document and resets it by
calling `load()`.

```js
const mediaElem = document.querySelector("video");
mediaElem.load();
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.load`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/load#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.load`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/load#browser_compatibility>_
