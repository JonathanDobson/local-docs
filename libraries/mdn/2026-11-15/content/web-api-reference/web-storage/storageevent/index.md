---
title: StorageEvent
slug: Web/API/StorageEvent
page-type: web-api-interface
browser-compat: api.StorageEvent
---

The **`StorageEvent`** interface is implemented by the `storage` event, which is
sent to a window
when a storage area the window has access to is changed within the context of another document.

## Constructor

- `StorageEvent()`
  - : Returns a newly constructed `StorageEvent` object.

## Instance properties

_In addition to the properties listed below, this interface inherits the properties of its parent interface, `Event`._

- `key` _(read-only)_
  - : Returns a string with the key for the storage item that was changed.
    The `key` attribute is `null` when the change is caused by the storage `clear()` method.
- `newValue` _(read-only)_
  - : Returns a string with the new value of the storage item that was changed.
    This value is `null` when the change has been invoked by storage `clear()` method,
    or the storage item has been removed from the storage.
- `oldValue` _(read-only)_
  - : Returns a string with the original value of the storage item that was changed.
    This value is `null` when the storage item has been newly added
    and therefore doesn't have any previous value.
- `storageArea` _(read-only)_
  - : Returns a `Storage` object that represents the storage object that was affected.
- `url` _(read-only)_
  - : Returns string with the URL of the document whose storage changed.

## Instance methods

_In addition to the methods listed below, this interface inherits the methods of its parent interface, `Event`._

- `initStorageEvent()` _(deprecated)_
  - : Initializes the event in a manner analogous to the similarly-named `initEvent()` method in the DOM Events interfaces. Use the constructor instead.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.StorageEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/StorageEvent#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.StorageEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/StorageEvent#browser_compatibility>_

## See also

- Web Storage API
