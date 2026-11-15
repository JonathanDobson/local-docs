---
title: "PushMessageData: arrayBuffer() method"
short-title: arrayBuffer()
slug: Web/API/PushMessageData/arrayBuffer
page-type: web-api-instance-method
browser-compat: api.PushMessageData.arrayBuffer
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is only available in Service Workers.

The **`arrayBuffer()`** method of the `PushMessageData` interface extracts push message data as an `ArrayBuffer` object.

## Syntax

```js-nolint
arrayBuffer()
```

### Parameters

None.

### Return value

An `ArrayBuffer`.

## Examples

```js
self.addEventListener("push", (event) => {
  const buffer = event.data.arrayBuffer();

  // do something with your array buffer
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.PushMessageData.arrayBuffer`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PushMessageData/arrayBuffer#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.PushMessageData.arrayBuffer`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PushMessageData/arrayBuffer#browser_compatibility>_
