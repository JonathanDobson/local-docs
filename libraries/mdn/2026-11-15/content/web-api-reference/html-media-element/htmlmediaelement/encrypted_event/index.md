---
title: "HTMLMediaElement: encrypted event"
short-title: encrypted
slug: Web/API/HTMLMediaElement/encrypted_event
page-type: web-api-event
browser-compat: api.HTMLMediaElement.encrypted_event
---

The `encrypted` event is fired when initialization data is found in the media that indicates it is encrypted.

This event is not cancelable and does not bubble.

## Syntax

Use the event name in `addEventListener()`:

```js-nolint
addEventListener("encrypted", (event) => { })
```

Alternatively, assign to the [event handler property](/en-US/docs/Web/API/Document_Object_Model/Events#using_onevent_properties) of the interface:

```js-nolint
onencrypted = (event) => { }
```

## Event type

A `MediaEncryptedEvent`. Inherits from `Event`.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.encrypted_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/encrypted_event#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.encrypted_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/encrypted_event#browser_compatibility>_

## See also

- `HTMLAudioElement`
- `HTMLVideoElement`
- `<audio>`
- `<video>`
- `MediaEncryptedEvent`
