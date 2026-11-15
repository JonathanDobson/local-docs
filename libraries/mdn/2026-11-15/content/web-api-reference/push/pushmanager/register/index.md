---
title: "PushManager: register() method"
short-title: register()
slug: Web/API/PushManager/register
page-type: web-api-instance-method
status:
  - deprecated
  - non-standard
browser-compat: api.PushManager.register
---

> **Non-standard:** this feature is not on a standards track.

> **Note:** This feature is available in Web Workers.

The **`register`** method is used to ask the system to request
a new endpoint for notifications.

> [!NOTE]
> This method has been superseded by `PushManager.subscribe()`.

## Syntax

```js-nolint
register()
```

### Parameters

None.

### Return value

A `DOMRequest` object to handle the success or failure of the method call.

If the method call is successful, the request's `result` will be a string,
which is the endpoint URL.

> [!NOTE]
> If you do not need the URL any more, please use
> `PushManager.unregister()` to clean up after yourself.

## Examples

```js
const req = navigator.push.register();

req.onsuccess = (e) => {
  const endpoint = req.result;
  console.log(`New endpoint: ${endpoint}`);
};

req.onerror = (e) => {
  console.error(`Error getting a new endpoint: ${e.error}`);
};
```

## Specifications

This feature is not part of any specification. It is no longer on track to become a standard.

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.PushManager.register`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PushManager/register#browser_compatibility>_

## See also

- `PushManager`
