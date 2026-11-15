---
title: "HTMLMediaElement: sinkId property"
short-title: sinkId
slug: Web/API/HTMLMediaElement/sinkId
page-type: web-api-instance-property
browser-compat: api.HTMLMediaElement.sinkId
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

The **`sinkId`** read-only property of the `HTMLMediaElement` interface returns a string that is the unique ID of the device to be used for playing audio output.

This ID should be one of the `MediaDeviceInfo.deviceId` values returned from `MediaDevices.enumerateDevices()`.
If the user agent default device is being used, it returns an empty string.

## Value

A string indicating the current audio output device, or the empty string if the default user agent output device is being used.

## Security requirements

Access to the property is subject to the following constraints:

- The property must be called in a [secure context](/en-US/docs/Web/Security/Defenses/Secure_Contexts).

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.sinkId`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/sinkId#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.sinkId`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/sinkId#browser_compatibility>_

## See also

- [Audio Output Devices API](/en-US/docs/Web/API/Audio_Output_Devices_API)
- `MediaDevices.selectAudioOutput()`
- `HTMLMediaElement.setSinkId()`
