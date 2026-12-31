---
title: "StorageEvent: StorageEvent() constructor"
short-title: StorageEvent()
slug: Web/API/StorageEvent/StorageEvent
page-type: web-api-constructor
browser-compat: api.StorageEvent.StorageEvent
---

The **`StorageEvent()`** constructor creates a new `StorageEvent` object.

## Syntax

```js-nolint
new StorageEvent(type)
new StorageEvent(type, options)
```

### Parameters

- `type`
  - : A string with the name of the type of the `StorageEvent`. It is case-sensitive and browsers set it to `storage`.
- `options` _(optional)_
  - : An object that, _in addition of the properties defined in `Event()`_, has the following properties:
    - `key` _(optional)_
      - : A string that represents the key for the storage item that changed. Defaults to `null`.
    - `oldValue` _(optional)_
      - : A string containing the original value of the storage item. Defaults to `null`.
    - `newValue` _(optional)_
      - : A string with the new value of the `key`. Defaults to `null`.
    - `url`
      - : A string with the URL of the document whose storage changed.
    - `storageArea` _(optional)_
      - : A `Storage` object that represents the storage that was affected. Defaults to `null`.

### Return value

A new `StorageEvent` object.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.StorageEvent.StorageEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/StorageEvent/StorageEvent#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.StorageEvent.StorageEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/StorageEvent/StorageEvent#browser_compatibility>_

## See also

- Web Storage API
