---
title: "HTMLMediaElement: remote property"
short-title: remote
slug: Web/API/HTMLMediaElement/remote
page-type: web-api-instance-property
browser-compat: api.HTMLMediaElement.remote
---

The **`remote`** read-only property of the `HTMLMediaElement` interface returns the `RemotePlayback` object associated with the media element. The `RemotePlayback` object allow the control of remote devices playing the media.

## Value

A `RemotePlayback` object associated with the media element.

## Example

```js
const el = document.createElement("audio");
const remotePlayback = el.remote;

remotePlayback.watchAvailability((availability) => {
  // Do something when the availability changes
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.remote`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/remote#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.remote`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/remote#browser_compatibility>_
