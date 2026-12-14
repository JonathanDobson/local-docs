---
title: "HTMLMediaElement: setSinkId() method"
short-title: setSinkId()
slug: Web/API/HTMLMediaElement/setSinkId
page-type: web-api-instance-method
browser-compat: api.HTMLMediaElement.setSinkId
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

The **`setSinkId()`** method of the `HTMLMediaElement` interface sets the ID of the audio device to use for output and returns a `Promise`.

This only works when the application is permitted to use the specified device.
For more information see the [security requirements](#security_requirements) below.

## Syntax

```js-nolint
setSinkId(sinkId)
```

### Parameters

- `sinkId`
  - : The `MediaDeviceInfo.deviceId` of the audio output device.

### Return value

A `Promise` that resolves to `undefined`.

### Exceptions

- `NotAllowedError` `DOMException`
  - : Returned if a [`speaker-selection`](/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/speaker-selection) [Permissions Policy](/en-US/docs/Web/HTTP/Guides/Permissions_Policy) is used to block use of audio outputs.
- `NotFoundError` `DOMException`
  - : Returned if the `deviceId` does not match any audio output device.
- `AbortError` `DOMException`
  - : Returned if switching the audio output device to the new audio device failed.

## Security requirements

Access to the API is subject to the following constraints:

- The method must be called in a [secure context](/en-US/docs/Web/Security/Defenses/Secure_Contexts).
- Access may be gated by the [`speaker-selection`](/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/speaker-selection) HTTP [Permission Policy](/en-US/docs/Web/HTTP/Guides/Permissions_Policy).
- User permission is required to access a non-default device.
  The user grants permission by selecting the device associated with the ID in the prompt displayed by `MediaDevices.selectAudioOutput()`.

## Examples

This example shows how to select an audio output device from the array returned by `MediaDevices.enumerateDevices()`, and set it as the sink for audio.
Note that the result of `enumerateDevices()` only includes devices for which user permission is not required or has already been granted.

```js
const devices = await navigator.mediaDevices.enumerateDevices();
const audioDevice = devices.find((device) => device.kind === "audiooutput");
const audio = document.createElement("audio");
await audio.setSinkId(audioDevice.deviceId);
console.log(`Audio is being output on ${audio.sinkId}`);
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.setSinkId`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/setSinkId#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.setSinkId`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/setSinkId#browser_compatibility>_

## See also

- [Audio Output Devices API](/en-US/docs/Web/API/Audio_Output_Devices_API)
- `MediaDevices.selectAudioOutput()`
- `HTMLMediaElement.sinkId`
