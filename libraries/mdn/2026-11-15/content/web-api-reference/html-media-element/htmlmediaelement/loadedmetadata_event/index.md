---
title: "HTMLMediaElement: loadedmetadata event"
short-title: loadedmetadata
slug: Web/API/HTMLMediaElement/loadedmetadata_event
page-type: web-api-event
browser-compat: api.HTMLMediaElement.loadedmetadata_event
---

The `loadedmetadata` event is fired when the metadata has been loaded.

## Syntax

Use the event name in `addEventListener()`:

```js-nolint
addEventListener("loadedmetadata", (event) => { })
```

Alternatively, assign to the [event handler property](/en-US/docs/Web/API/Document_Object_Model/Events#using_onevent_properties) of the interface:

```js-nolint
onloadedmetadata = (event) => { }
```

## Event type

A generic `Event`.

## Examples

These examples add an event listener for the HTMLMediaElement's `loadedmetadata` event, then post a message when that event handler has reacted to the event firing.

Using `addEventListener()`:

```js
const video = document.querySelector("video");

video.addEventListener("loadedmetadata", (event) => {
  console.log(
    "The duration and dimensions of the media and tracks are now known.",
  );
});
```

Using the `onloadedmetadata` event handler property (but note that this replaces other event listeners added using `onloadedmetadata`, if any):

```js
const video = document.querySelector("video");

video.onloadedmetadata = (event) => {
  console.log(
    "The duration and dimensions of the media and tracks are now known.",
  );
};
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.loadedmetadata_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/loadedmetadata_event#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.loadedmetadata_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/loadedmetadata_event#browser_compatibility>_

## Related Events

- The HTMLMediaElement `playing` event
- The HTMLMediaElement `waiting` event
- The HTMLMediaElement `seeking` event
- The HTMLMediaElement `seeked` event
- The HTMLMediaElement `ended` event
- The HTMLMediaElement `loadeddata` event
- The HTMLMediaElement `canplay` event
- The HTMLMediaElement `canplaythrough` event
- The HTMLMediaElement `durationchange` event
- The HTMLMediaElement `timeupdate` event
- The HTMLMediaElement `play` event
- The HTMLMediaElement `pause` event
- The HTMLMediaElement `ratechange` event
- The HTMLMediaElement `volumechange` event
- The HTMLMediaElement `suspend` event
- The HTMLMediaElement `emptied` event
- The HTMLMediaElement `stalled` event

## See also

- `HTMLAudioElement`
- `HTMLVideoElement`
- `<audio>`
- `<video>`
