---
title: "StorageEvent: initStorageEvent() method"
short-title: initStorageEvent()
slug: Web/API/StorageEvent/initStorageEvent
page-type: web-api-instance-method
status:
  - deprecated
browser-compat: api.StorageEvent.initStorageEvent
---

The **`StorageEvent.initStorageEvent()`** method is used to initialize the value of a `StorageEvent`.

## Syntax

```js-nolint
initStorageEvent(type)
initStorageEvent(type, canBubble)
initStorageEvent(type, canBubble, cancelable)
initStorageEvent(type, canBubble, cancelable, key)
initStorageEvent(type, canBubble, cancelable, key, oldValue)
initStorageEvent(type, canBubble, cancelable, key, oldValue, newValue)
initStorageEvent(type, canBubble, cancelable, key, oldValue, newValue, url)
initStorageEvent(type, canBubble, cancelable, key, oldValue, newValue, url, storageArea)
```

### Parameters

- `typeArg`
  - : The name of the event.
- `canBubble` _(optional)_
  - : A boolean indicating whether the event bubbles up through the DOM or not.
- `cancelable` _(optional)_
  - : A boolean indicating whether the event is cancelable.
- `key` _(optional)_
  - : The key whose value is changing as a result of this event.
- `oldValue` _(optional)_
  - : The key's old value.
- `newValue` _(optional)_
  - : The key's new value.
- `url` _(optional)_
  - : The URL of the document initiating the change.
- `storageArea` _(optional)_
  - : The `Storage` object representing the storage area on which this event occurred.

### Return value

None (`undefined`).

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.StorageEvent.initStorageEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/StorageEvent/initStorageEvent#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.StorageEvent.initStorageEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/StorageEvent/initStorageEvent#browser_compatibility>_

## See also

- Web Storage API
- The constructor to use instead of this deprecated method: `StorageEvent()`.
