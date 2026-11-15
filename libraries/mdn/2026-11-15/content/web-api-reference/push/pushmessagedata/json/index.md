---
title: "PushMessageData: json() method"
short-title: json()
slug: Web/API/PushMessageData/json
page-type: web-api-instance-method
browser-compat: api.PushMessageData.json
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is only available in Service Workers.

The **`json()`** method of the `PushMessageData` interface extracts push message data by parsing it as a [JSON](/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON) string and returning the result.

## Syntax

```js-nolint
json()
```

### Parameters

None.

### Return value

The result of parsing push event data as JSON. This could be anything that can be represented by JSON — an object, an array, a string, a number…

## Examples

```js
self.addEventListener("push", (event) => {
  const myData = event.data.json();

  // do something with your data
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.PushMessageData.json`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PushMessageData/json#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.PushMessageData.json`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PushMessageData/json#browser_compatibility>_
