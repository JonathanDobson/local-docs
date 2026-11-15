---
title: "HTMLMediaElement: error event"
short-title: error
slug: Web/API/HTMLMediaElement/error_event
page-type: web-api-event
browser-compat: api.HTMLMediaElement.error_event
---

The **`error`** event is fired when the resource could not be loaded due to an error (for example, a network connectivity problem).

This event is not cancelable and does not bubble.

## Syntax

Use the event name in `addEventListener()`:

```js-nolint
addEventListener("error", (event) => { })
```

Alternatively, assign to the [event handler property](/en-US/docs/Web/API/Document_Object_Model/Events#using_onevent_properties) of the interface:

```js-nolint
onerror = (event) => { }
```

## Event type

A generic `Event`.

## Examples

```js
const video = document.querySelector("video");
const videoSrc = "https://path/to/video.webm";

video.addEventListener("error", () => {
  console.error(`Error loading: ${videoSrc}`);
});

video.setAttribute("src", videoSrc);
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.error_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/error_event#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.error_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/error_event#browser_compatibility>_

## See also

- `HTMLAudioElement`
- `HTMLVideoElement`
- `<audio>`
- `<video>`
