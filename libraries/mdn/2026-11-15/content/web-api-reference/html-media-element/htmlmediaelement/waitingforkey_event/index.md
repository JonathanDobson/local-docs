---
title: "HTMLMediaElement: waitingforkey event"
short-title: waitingforkey
slug: Web/API/HTMLMediaElement/waitingforkey_event
page-type: web-api-event
browser-compat: api.HTMLMediaElement.waitingforkey_event
---

The `waitingforkey` event is fired at a media element when it is first unable to play because it needs a key to decode the following data, and playback is stopped.

If the video frame and/or audio data for the current playback position have been decoded, `readyState` is set to [`HAVE_CURRENT_DATA`](/en-US/docs/Web/API/HTMLMediaElement/readyState#htmlmediaelement.have_current_data).
Otherwise, including if the data was previously available but isn't anymore, the `readyState` is set to [`HAVE_METADATA`](/en-US/docs/Web/API/HTMLMediaElement/readyState#htmlmediaelement.have_metadata).

## Syntax

Use the event name in `addEventListener()`:

```js-nolint
addEventListener("waitingforkey", (event) => { })
```

Alternatively, assign to the [event handler property](/en-US/docs/Web/API/Document_Object_Model/Events#using_onevent_properties) of the interface:

```js-nolint
onwaitingforkey = (event) => { }
```

## Event type

An `Event`.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.waitingforkey_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/waitingforkey_event#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.waitingforkey_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/waitingforkey_event#browser_compatibility>_

## See also

- `HTMLAudioElement`
- `HTMLVideoElement`
- `<audio>`
- `<video>`
