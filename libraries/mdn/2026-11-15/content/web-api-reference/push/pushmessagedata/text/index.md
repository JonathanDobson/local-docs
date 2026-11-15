---
title: "PushMessageData: text() method"
short-title: text()
slug: Web/API/PushMessageData/text
page-type: web-api-instance-method
browser-compat: api.PushMessageData.text
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is only available in Service Workers.

The **`text()`** method of the `PushMessageData` interface extracts push message data as a plain text string.

## Syntax

```js-nolint
text()
```

### Parameters

None.

### Return value

A string.

## Examples

```js
self.addEventListener("push", (event) => {
  const textObj = event.data.text();

  // do something with your text
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.PushMessageData.text`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PushMessageData/text#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.PushMessageData.text`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PushMessageData/text#browser_compatibility>_
