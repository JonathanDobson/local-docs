---
title: "PushMessageData: blob() method"
short-title: blob()
slug: Web/API/PushMessageData/blob
page-type: web-api-instance-method
browser-compat: api.PushMessageData.blob
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is only available in Service Workers.

The **`blob()`** method of the `PushMessageData` interface extracts push message data as a `Blob` object.

## Syntax

```js-nolint
blob()
```

### Parameters

None.

### Return value

A `Blob`.

## Examples

```js
self.addEventListener("push", (event) => {
  const blob = event.data.blob();

  // do something with your Blob
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.PushMessageData.blob`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PushMessageData/blob#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.PushMessageData.blob`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PushMessageData/blob#browser_compatibility>_
