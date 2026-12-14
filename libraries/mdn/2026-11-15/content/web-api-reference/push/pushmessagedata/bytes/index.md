---
title: "PushMessageData: bytes() method"
short-title: bytes()
slug: Web/API/PushMessageData/bytes
page-type: web-api-instance-method
browser-compat: api.PushMessageData.bytes
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is only available in Service Workers.

The **`bytes()`** method of the `PushMessageData` interface extracts push message data as a `Uint8Array` object.

## Syntax

```js-nolint
bytes()
```

### Parameters

None.

### Return value

A `Uint8Array`.

### Exceptions

The returned `Uint8Array` is backed by an `ArrayBuffer` of bytes.
Exceptions thrown during creation of this backing buffer are re-thrown.

See [`TypedArray`](/en-US/docs/Web/JavaScript/Reference/Global_Objects/TypedArray#exceptions).

## Examples

```js
self.addEventListener("push", (event) => {
  const buffer = event.data.bytes();

  // do something with your typed array
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.PushMessageData.bytes`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PushMessageData/bytes#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.PushMessageData.bytes`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PushMessageData/bytes#browser_compatibility>_
